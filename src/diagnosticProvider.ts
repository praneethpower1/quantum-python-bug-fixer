import * as vscode from 'vscode';
import { MLModelManager } from './mlModelManager';
import { ConfigurationManager } from './configurationManager';

export class PythonDiagnosticProvider {
    constructor(
        private mlModelManager: MLModelManager,
        private configurationManager: ConfigurationManager
    ) {}

    async provideDiagnostics(document: vscode.TextDocument, collection: vscode.DiagnosticCollection): Promise<void> {
        if (!this.configurationManager.isEnabled()) {
            collection.clear();
            return;
        }

        // Clear existing diagnostics
        collection.clear();

        // Get the full text of the document
        const text = document.getText();
        
        // Analyze the code for potential issues
        this.analyzeCode(document, text, collection);
    }

    private async analyzeCode(
        document: vscode.TextDocument, 
        text: string, 
        collection: vscode.DiagnosticCollection
    ): Promise<void> {
        try {
            // Get predictions from ML model
            const predictions = await this.mlModelManager.predictFixes(text);
            
            // Convert predictions to diagnostics
            const diagnostics: vscode.Diagnostic[] = [];
            
            for (const prediction of predictions) {
                if (prediction.confidence >= this.configurationManager.getConfidenceThreshold()) {
                    const diagnostic = this.createDiagnostic(document, prediction);
                    if (diagnostic) {
                        diagnostics.push(diagnostic);
                    }
                }
            }

            // Add diagnostics to collection
            if (diagnostics.length > 0) {
                collection.set(document.uri, diagnostics);
            }
        } catch (error) {
            console.error('Error analyzing code:', error);
        }
    }

    private createDiagnostic(
        document: vscode.TextDocument, 
        prediction: any
    ): vscode.Diagnostic | null {
        try {
            // Find the line and column where the issue is
            const position = this.findIssuePosition(document, prediction.buggyCode);
            
            if (!position) {
                return null;
            }

            const range = new vscode.Range(position, position);
            
            const diagnostic = new vscode.Diagnostic(
                range,
                `Potential issue detected (confidence: ${(prediction.confidence * 100).toFixed(1)}%)`,
                vscode.DiagnosticSeverity.Warning
            );

            diagnostic.source = 'Python Auto Fix';
            diagnostic.code = 'AUTOFIX';
            
            // Store the fix suggestion in the diagnostic
            (diagnostic as any).fixSuggestion = prediction.fixedCode;
            (diagnostic as any).confidence = prediction.confidence;

            return diagnostic;
        } catch (error) {
            console.error('Error creating diagnostic:', error);
            return null;
        }
    }

    private findIssuePosition(document: vscode.TextDocument, buggyCode: string): vscode.Position | null {
        // Simple approach: find the first occurrence of the buggy code
        const text = document.getText();
        const index = text.indexOf(buggyCode);
        
        if (index === -1) {
            return null;
        }

        return document.positionAt(index);
    }
}
