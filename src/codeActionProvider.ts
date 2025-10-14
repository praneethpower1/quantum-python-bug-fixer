import * as vscode from 'vscode';
import { MLModelManager } from './mlModelManager';
import { ConfigurationManager } from './configurationManager';

export class PythonCodeActionProvider implements vscode.CodeActionProvider {
    constructor(
        private mlModelManager: MLModelManager,
        private configurationManager: ConfigurationManager
    ) {}

    provideCodeActions(
        document: vscode.TextDocument,
        range: vscode.Range | vscode.Selection,
        context: vscode.CodeActionContext,
        token: vscode.CancellationToken
    ): vscode.ProviderResult<(vscode.Command | vscode.CodeAction)[]> {
        if (!this.configurationManager.isEnabled()) {
            return [];
        }

        const actions: vscode.CodeAction[] = [];

        // Process each diagnostic
        for (const diagnostic of context.diagnostics) {
            if (diagnostic.source === 'Python Auto Fix' && diagnostic.code === 'AUTOFIX') {
                const fixAction = this.createFixAction(document, range, diagnostic);
                if (fixAction) {
                    actions.push(fixAction);
                }
            }
        }

        // If no diagnostics but user selected text, analyze the selection
        if (actions.length === 0 && !range.isEmpty) {
            const analyzeAction = this.createAnalyzeAction(document, range);
            if (analyzeAction) {
                actions.push(analyzeAction);
            }
        }

        return actions;
    }

    private createFixAction(
        document: vscode.TextDocument,
        range: vscode.Range,
        diagnostic: vscode.Diagnostic
    ): vscode.CodeAction | null {
        const fixSuggestion = (diagnostic as any).fixSuggestion;
        const confidence = (diagnostic as any).confidence;

        if (!fixSuggestion) {
            return null;
        }

        const action = new vscode.CodeAction(
            `Apply fix (${(confidence * 100).toFixed(1)}% confidence)`,
            vscode.CodeActionKind.QuickFix
        );

        action.diagnostics = [diagnostic];
        action.isPreferred = confidence > 0.8;

        // Create the edit
        const edit = new vscode.WorkspaceEdit();
        
        // Find the range to replace
        const replaceRange = this.findReplaceRange(document, diagnostic);
        if (replaceRange) {
            edit.replace(document.uri, replaceRange, fixSuggestion);
            action.edit = edit;
        }

        return action;
    }

    private createAnalyzeAction(
        document: vscode.TextDocument,
        range: vscode.Range
    ): vscode.CodeAction | null {
        const action = new vscode.CodeAction(
            'Analyze selected code for potential fixes',
            vscode.CodeActionKind.QuickFix
        );

        action.command = {
            command: 'pythonAutoFix.analyzeSelection',
            title: 'Analyze Selection',
            arguments: [document, range]
        };

        return action;
    }

    private findReplaceRange(document: vscode.TextDocument, diagnostic: vscode.Diagnostic): vscode.Range | null {
        // For now, use the diagnostic range
        // In a more sophisticated implementation, you might want to find the exact
        // range of the buggy code to replace
        return diagnostic.range;
    }
}
