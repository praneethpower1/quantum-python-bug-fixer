import * as vscode from 'vscode';
import { PythonDiagnosticProvider } from './diagnosticProvider';
import { PythonCodeActionProvider } from './codeActionProvider';
import { MLModelManager } from './mlModelManager';
import { ConfigurationManager } from './configurationManager';

let diagnosticProvider: PythonDiagnosticProvider;
let codeActionProvider: PythonCodeActionProvider;
let mlModelManager: MLModelManager;
let configurationManager: ConfigurationManager;

export function activate(context: vscode.ExtensionContext) {
    console.log('Python Auto Fix extension is now active!');

    // Initialize managers
    configurationManager = new ConfigurationManager();
    mlModelManager = new MLModelManager(context);
    
    // Initialize providers
    diagnosticProvider = new PythonDiagnosticProvider(mlModelManager, configurationManager);
    codeActionProvider = new PythonCodeActionProvider(mlModelManager, configurationManager);

    // Register diagnostic provider
    const diagnosticCollection = vscode.languages.createDiagnosticCollection('python-autofix');
    context.subscriptions.push(diagnosticCollection);
    
    // Register providers
    // Note: VS Code doesn't have registerDiagnosticProvider, we'll handle diagnostics manually
    
    context.subscriptions.push(
        vscode.languages.registerCodeActionsProvider('python', codeActionProvider, {
            providedCodeActionKinds: [vscode.CodeActionKind.QuickFix]
        })
    );

    // Register commands
    const enableCommand = vscode.commands.registerCommand('pythonAutoFix.enable', () => {
        configurationManager.setEnabled(true);
        vscode.window.showInformationMessage('Python Auto Fix enabled');
    });

    const disableCommand = vscode.commands.registerCommand('pythonAutoFix.disable', () => {
        configurationManager.setEnabled(false);
        vscode.window.showInformationMessage('Python Auto Fix disabled');
    });

    const retrainCommand = vscode.commands.registerCommand('pythonAutoFix.retrainModel', async () => {
        vscode.window.showInformationMessage('Retraining ML model...');
        try {
            await mlModelManager.retrainModel();
            vscode.window.showInformationMessage('ML model retrained successfully');
        } catch (error) {
            vscode.window.showErrorMessage(`Failed to retrain model: ${error}`);
        }
    });

    context.subscriptions.push(enableCommand, disableCommand, retrainCommand);

    // Watch for document changes
    context.subscriptions.push(
        vscode.workspace.onDidChangeTextDocument(async event => {
            if (event.document.languageId === 'python' && configurationManager.isEnabled()) {
                await diagnosticProvider.provideDiagnostics(event.document, diagnosticCollection);
            }
        })
    );

    // Watch for document open
    context.subscriptions.push(
        vscode.workspace.onDidOpenTextDocument(async document => {
            if (document.languageId === 'python' && configurationManager.isEnabled()) {
                await diagnosticProvider.provideDiagnostics(document, diagnosticCollection);
            }
        })
    );

    // Initialize model
    mlModelManager.initializeModel().catch(error => {
        console.error('Failed to initialize ML model:', error);
        vscode.window.showErrorMessage('Failed to initialize ML model. Please check the logs.');
    });
}

export function deactivate() {
    if (mlModelManager) {
        mlModelManager.cleanup();
    }
}
