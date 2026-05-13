/**
 * KAY-O IDE - Frontend JavaScript
 * Handles UI interactions, code execution, and dynamic content loading
 */

// DOM Elements
const codeInput = document.getElementById('code-input');
const runBtn = document.getElementById('run-btn');
const compileBtn = document.getElementById('compile-btn');
const clearBtn = document.getElementById('clear-btn');
const formatBtn = document.getElementById('format-btn');
const outputClearBtn = document.getElementById('output-clear-btn');
const outputDisplay = document.getElementById('output-display');
const errorsContainer = document.getElementById('errors-container');
const errorsList = document.getElementById('errors-list');
const status = document.getElementById('status');
const machineCodeDisplay = document.getElementById('machine-code-display');
const machineCodeContainer = document.getElementById('machine-code-container');
const machineNoData = document.getElementById('machine-no-data');
const machineClearBtn = document.getElementById('machine-clear-btn');
const tabButtons = document.querySelectorAll('.tab-button');
const tabContents = document.querySelectorAll('.tab-content');

// Tab Navigation
tabButtons.forEach(button => {
    button.addEventListener('click', () => {
        const tabName = button.getAttribute('data-tab');
        
        // Remove active class from all buttons and contents
        tabButtons.forEach(btn => btn.classList.remove('active'));
        tabContents.forEach(content => content.classList.remove('active'));
        
        // Add active class to clicked button and corresponding content
        button.classList.add('active');
        document.getElementById(`${tabName}-tab`).classList.add('active');
        
        // Load content for specific tabs
        if (tabName === 'examples') {
            loadExamples();
        } else if (tabName === 'docs') {
            loadDocumentation();
        }
    });
});

// Run Code
runBtn.addEventListener('click', executeCode);
codeInput.addEventListener('keydown', (e) => {
    // Ctrl+Enter to execute
    if (e.ctrlKey && e.key === 'Enter') {
        executeCode();
    }
});

// Compile Code
compileBtn.addEventListener('click', compileCode);

// Clear Code
clearBtn.addEventListener('click', () => {
    if (codeInput.value && confirm('Are you sure you want to clear the code?')) {
        codeInput.value = '';
        codeInput.focus();
    }
});

// Format Code (Simple indentation)
formatBtn.addEventListener('click', formatCode);

// Clear Output
outputClearBtn.addEventListener('click', () => {
    outputDisplay.textContent = '';
    errorsContainer.style.display = 'none';
    status.textContent = '';
    status.className = 'status-message';
});

// Clear Machine Code
machineClearBtn.addEventListener('click', () => {
    machineCodeDisplay.textContent = '';
    machineCodeContainer.style.display = 'none';
    machineNoData.style.display = 'block';
});

/**
 * Execute KAY-O Code
 */
async function executeCode() {
    const code = codeInput.value.trim();
    
    if (!code) {
        showStatus('Please enter some code to execute', 'error');
        return;
    }
    
    // Clear previous output
    outputDisplay.textContent = '';
    errorsContainer.style.display = 'none';
    status.textContent = '';
    
    // Show loading status
    showStatus('Executing...', 'loading');
    runBtn.disabled = true;
    runBtn.textContent = '⏳ Running...';
    
    try {
        const response = await fetch('/api/execute', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ code: code })
        });
        
        const result = await response.json();
        
        // Display output
        if (result.output && result.output.length > 0) {
            outputDisplay.textContent = result.output.join('\n');
        } else if (result.success) {
            outputDisplay.textContent = '(No output)';
        }
        
        // Display errors
        if (result.errors && result.errors.length > 0) {
            errorsContainer.style.display = 'block';
            errorsList.innerHTML = '';
            result.errors.forEach(error => {
                const errorItem = document.createElement('div');
                errorItem.className = 'error-item';
                errorItem.textContent = error;
                errorsList.appendChild(errorItem);
            });
            showStatus(`✗ Execution failed with ${result.errors.length} error(s)`, 'error');
        } else {
            showStatus('✓ Execution successful', 'success');
        }
    } catch (error) {
        outputDisplay.textContent = '';
        showStatus(`Server error: ${error.message}`, 'error');
        console.error('Execution error:', error);
    } finally {
        runBtn.disabled = false;
        runBtn.textContent = '▶ Run Code';
    }
}

/**
 * Compile KAY-O Code to MIPS Machine Code
 */
async function compileCode() {
    const code = codeInput.value.trim();
    
    if (!code) {
        showStatus('Please enter some code to compile', 'error');
        return;
    }
    
    // Clear previous machine code
    machineCodeDisplay.textContent = '';
    machineCodeContainer.style.display = 'none';
    machineNoData.style.display = 'block';
    
    // Show loading status
    showStatus('Compiling to MIPS...', 'loading');
    compileBtn.disabled = true;
    compileBtn.textContent = '⏳ Compiling...';
    
    try {
        const response = await fetch('/api/compile', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ code: code })
        });
        
        const result = await response.json();
        
        // Display MIPS code
        if (result.codeSection && result.codeSection.length > 0) {
            machineCodeDisplay.innerHTML = '';
            
            // Add data section header if it exists
            if (result.dataSection && result.dataSection.length > 0) {
                const dataHeader = document.createElement('div');
                dataHeader.className = 'data-section-header';
                dataHeader.innerHTML = '<strong>.data section:</strong>';
                machineCodeDisplay.appendChild(dataHeader);
                
                result.dataSection.forEach((data) => {
                    const dataRow = document.createElement('div');
                    dataRow.className = 'data-row';
                    dataRow.innerHTML = `
                        <code>${data.label}: ${data.directive} ${data.value}</code>
                    `;
                    machineCodeDisplay.appendChild(dataRow);
                });
                
                const codeSectionLabel = document.createElement('div');
                codeSectionLabel.className = 'code-section-label';
                codeSectionLabel.innerHTML = '<strong>.code section:</strong>';
                machineCodeDisplay.appendChild(codeSectionLabel);
            }
            
            // Add code section
            result.codeSection.forEach((instr, index) => {
                const row = document.createElement('div');
                row.className = 'machine-code-row';
                row.innerHTML = `
                    <div class="mc-column mc-line">${instr.line || index}</div>
                    <div class="mc-column mc-opcode"><code>${escapeHtml(instr.assembly)}</code></div>
                    <div class="mc-column mc-hex"><code>${instr.hex}</code></div>
                    <div class="mc-column mc-binary" title="Click to copy"><code>${instr.binary}</code></div>
                `;
                
                // Add copy to clipboard functionality
                const binaryCode = row.querySelector('.mc-binary code');
                binaryCode.style.cursor = 'pointer';
                binaryCode.addEventListener('click', () => {
                    navigator.clipboard.writeText(instr.binary);
                    showStatus('Binary copied to clipboard', 'success');
                    setTimeout(() => {
                        status.textContent = '';
                    }, 2000);
                });
                
                machineCodeDisplay.appendChild(row);
            });
            
            machineNoData.style.display = 'none';
            machineCodeContainer.style.display = 'block';
            showStatus(`✓ MIPS Compilation successful (${result.codeSection.length} instructions)`, 'success');
        } else if (result.success) {
            machineCodeDisplay.textContent = '(No instructions generated)';
            machineNoData.style.display = 'none';
            machineCodeContainer.style.display = 'block';
            showStatus('✓ Compilation successful (no code)', 'success');
        }
        
        // Display errors
        if (result.errors && result.errors.length > 0) {
            errorsContainer.style.display = 'block';
            errorsList.innerHTML = '';
            result.errors.forEach(error => {
                const errorItem = document.createElement('div');
                errorItem.className = 'error-item';
                errorItem.textContent = error;
                errorsList.appendChild(errorItem);
            });
            showStatus(`✗ Compilation failed with ${result.errors.length} error(s)`, 'error');
        }
    } catch (error) {
        machineCodeDisplay.textContent = '';
        showStatus(`Server error: ${error.message}`, 'error');
        console.error('Compilation error:', error);
    } finally {
        compileBtn.disabled = false;
        compileBtn.textContent = '⚙ Compile';
    }
}

/**
 * Load Example Programs
 */
async function loadExamples() {
    const examplesList = document.getElementById('examples-list');
    
    // Check if already loaded
    if (examplesList.children.length > 0) {
        return;
    }
    
    try {
        const response = await fetch('/api/examples');
        const examples = await response.json();
        
        examplesList.innerHTML = '';
        
        for (const [key, example] of Object.entries(examples)) {
            const card = document.createElement('div');
            card.className = 'example-card';
            
            const title = document.createElement('h3');
            title.textContent = example.name;
            
            const codeBlock = document.createElement('pre');
            const code = document.createElement('code');
            code.textContent = example.code;
            codeBlock.appendChild(code);
            
            const button = document.createElement('button');
            button.className = 'btn btn-primary';
            button.textContent = '📋 Load Example';
            button.onclick = () => {
                codeInput.value = example.code;
                document.querySelector('[data-tab="editor"]').click();
                codeInput.focus();
            };
            
            card.appendChild(title);
            card.appendChild(codeBlock);
            card.appendChild(button);
            examplesList.appendChild(card);
        }
        
        // Highlight code
        document.querySelectorAll('pre code').forEach(block => {
            hljs.highlightElement(block);
        });
    } catch (error) {
        console.error('Error loading examples:', error);
        examplesList.innerHTML = '<p>Error loading examples</p>';
    }
}

/**
 * Load Documentation
 */
async function loadDocumentation() {
    const docsContent = document.getElementById('docs-content');
    
    // Check if already loaded
    if (docsContent.children.length > 0) {
        return;
    }
    
    try {
        const response = await fetch('/api/documentation');
        const docs = await response.json();
        
        docsContent.innerHTML = '';
        
        // Syntax Section
        const syntaxSection = document.createElement('div');
        syntaxSection.className = 'doc-section';
        syntaxSection.innerHTML = `<h3>${docs.syntax.title}</h3>`;
        
        docs.syntax.sections.forEach(section => {
            const subsection = document.createElement('div');
            subsection.className = 'doc-subsection';
            subsection.innerHTML = `
                <h4>${section.title}</h4>
                <p>${section.description}</p>
                <div>${section.examples.map(ex => `<div class="doc-example">${escapeHtml(ex)}</div>`).join('')}</div>
            `;
            syntaxSection.appendChild(subsection);
        });
        docsContent.appendChild(syntaxSection);
        
        // Data Types Section
        const typesSection = document.createElement('div');
        typesSection.className = 'doc-section';
        typesSection.innerHTML = `<h3>${docs.data_types.title}</h3>`;
        
        const typesTable = document.createElement('table');
        typesTable.className = 'doc-table';
        typesTable.innerHTML = `
            <thead>
                <tr>
                    <th>Type</th>
                    <th>Description</th>
                    <th>Example</th>
                </tr>
            </thead>
            <tbody>
                ${docs.data_types.types.map(type => `
                    <tr>
                        <td><strong>${type.name}</strong></td>
                        <td>${type.description}</td>
                        <td><code>${escapeHtml(type.example)}</code></td>
                    </tr>
                `).join('')}
            </tbody>
        `;
        typesSection.appendChild(typesTable);
        docsContent.appendChild(typesSection);
        
        // Operators Section
        const opsSection = document.createElement('div');
        opsSection.className = 'doc-section';
        opsSection.innerHTML = `<h3>${docs.operators.title}</h3>`;
        
        const opsTable = document.createElement('table');
        opsTable.className = 'doc-table';
        opsTable.innerHTML = `
            <thead>
                <tr>
                    <th>Operator</th>
                    <th>Name</th>
                    <th>Example</th>
                </tr>
            </thead>
            <tbody>
                ${docs.operators.operators.map(op => `
                    <tr>
                        <td><strong>${op.symbol}</strong></td>
                        <td>${op.name}</td>
                        <td><code>${escapeHtml(op.example)}</code></td>
                    </tr>
                `).join('')}
            </tbody>
        `;
        opsSection.appendChild(opsTable);
        docsContent.appendChild(opsSection);
    } catch (error) {
        console.error('Error loading documentation:', error);
        docsContent.innerHTML = '<p>Error loading documentation</p>';
    }
}

/**
 * Format Code (Add basic indentation)
 */
function formatCode() {
    let code = codeInput.value;
    
    // Simple formatting rules
    code = code.split('\n').map(line => {
        line = line.trim();
        if (line.length === 0) return '';
        
        // Add basic indentation
        let indent = '';
        if (line.includes('{')) indent += '  ';
        
        return indent + line;
    }).join('\n');
    
    codeInput.value = code;
}

/**
 * Show Status Message
 */
function showStatus(message, type = 'info') {
    status.textContent = message;
    status.className = `status-message ${type}`;
}

/**
 * Escape HTML Special Characters
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Initialize on page load
 */
document.addEventListener('DOMContentLoaded', () => {
    // Focus on code input
    codeInput.focus();
    
    // Load initial documentation hints (optional)
    // You can add keyboard shortcuts info here
    
    console.log('KAY-O IDE loaded successfully');
});

/**
 * Keyboard Shortcuts
 */
document.addEventListener('keydown', (e) => {
    // Ctrl+Shift+H for help (toggle docs)
    if (e.ctrlKey && e.shiftKey && e.key === 'H') {
        e.preventDefault();
        document.querySelector('[data-tab="docs"]').click();
    }
});
