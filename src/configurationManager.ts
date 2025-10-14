import * as vscode from 'vscode';

export class ConfigurationManager {
    private static readonly CONFIG_SECTION = 'pythonAutoFix';

    public isEnabled(): boolean {
        const config = vscode.workspace.getConfiguration(ConfigurationManager.CONFIG_SECTION);
        return config.get<boolean>('enabled', true);
    }

    public setEnabled(enabled: boolean): void {
        const config = vscode.workspace.getConfiguration(ConfigurationManager.CONFIG_SECTION);
        config.update('enabled', enabled, vscode.ConfigurationTarget.Global);
    }

    public getConfidenceThreshold(): number {
        const config = vscode.workspace.getConfiguration(ConfigurationManager.CONFIG_SECTION);
        return config.get<number>('confidenceThreshold', 0.7);
    }

    public isAutoApplyFixes(): boolean {
        const config = vscode.workspace.getConfiguration(ConfigurationManager.CONFIG_SECTION);
        return config.get<boolean>('autoApplyFixes', false);
    }

    public onConfigurationChanged(callback: () => void): vscode.Disposable {
        return vscode.workspace.onDidChangeConfiguration(event => {
            if (event.affectsConfiguration(ConfigurationManager.CONFIG_SECTION)) {
                callback();
            }
        });
    }
}
