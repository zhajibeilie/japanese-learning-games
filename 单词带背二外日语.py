<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>单词带背系统</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/xlsx/0.18.5/xlsx.full.min.js"></script>
    <style>
        /* 添加到现有的发音选择器样式下方 */
.jp-pronunciation-switch {
    background: linear-gradient(135deg, #dc3545, #b02a37);
    color: white;
    border: none;
    padding: 10px 20px;
    border-radius: 20px;
    cursor: pointer;
    transition: all 0.3s;
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 10px;
    font-size: 1rem;
    box-shadow: 0 4px 10px rgba(220, 53, 69, 0.2);
}

.jp-pronunciation-switch:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(220, 53, 69, 0.3);
}

.jp-pronunciation-switch.active {
    background: linear-gradient(135deg, #28a745, #218838);
    box-shadow: 0 4px 10px rgba(40, 167, 69, 0.2);
}

.jp-pronunciation-switch.active:hover {
    box-shadow: 0 6px 15px rgba(40, 167, 69, 0.3);
}

/* 单词卡片中的发音提示 */
.word-card .pronunciation-hint {
    font-size: 0.8rem;
    color: #666;
    margin-top: 5px;
    text-align: center;
}
        /* 在CSS部分添加 */
.word-detail-section {
    margin-bottom: 20px;
    padding: 15px;
    background: #f8f9fa;
    border-radius: 10px;
}

.word-detail-section h4 {
    color: var(--secondary);
    margin-bottom: 10px;
    padding-bottom: 5px;
    border-bottom: 2px solid var(--info);
}

.word-detail-item {
    margin: 8px 0;
    padding: 8px 12px;
    background: white;
    border-radius: 8px;
    border-left: 4px solid var(--primary);
}

.word-detail-example {
    font-style: italic;
    color: #666;
    margin-top: 5px;
    padding-left: 10px;
    border-left: 2px solid #ddd;
}

.word-detail-loading {
    text-align: center;
    padding: 30px;
    color: var(--primary);
}

.word-detail-error {
    text-align: center;
    padding: 30px;
    color: var(--danger);
}

.word-detail-header {
    text-align: center;
    margin-bottom: 20px;
    padding-bottom: 15px;
    border-bottom: 2px solid #eee;
}

.word-detail-word {
    font-size: 2.5rem;
    color: var(--secondary);
    margin-bottom: 10px;
    cursor: pointer;
}

.word-detail-phonetic {
    font-size: 1.2rem;
    color: #666;
    margin-bottom: 5px;
}

.word-detail-meaning {
    font-size: 1.3rem;
    color: var(--primary);
}
        /* 发音选择器样式 */
.pronunciation-selector {
    display: flex;
    gap: 10px;
    align-items: center;
    margin: 10px 0;
}

.pronunciation-option {
    padding: 8px 15px;
    border: 2px solid #ddd;
    border-radius: 20px;
    cursor: pointer;
    transition: all 0.3s;
}

.pronunciation-option.active {
    background: var(--primary);
    color: white;
    border-color: var(--primary);
}
        /* 添加导入标签样式 */
.import-tabs {
    display: flex;
    margin-bottom: 15px;
    border-bottom: 1px solid #ddd;
}

.import-tab {
    padding: 10px 20px;
    background: #f1f3f5;
    border: none;
    cursor: pointer;
    border-radius: 5px 5px 0 0;
}

.import-tab.active {
    background: var(--primary);
    color: white;
}
        .status-badge {
        padding: 3px 8px;
        border-radius: 10px;
        font-size: 0.8rem;
        margin-left: 10px;
    }
    .learning-badge {
        background-color: #4895ef;
        color: white;
    }
    .review-badge {
        background-color: #f72585;
        color: white;
    }
        /* 新增词库卡片样式 */
        .lib-card {
            background: var(--card-bg);
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.08);
            transition: all 0.3s;
            border: 2px solid transparent;
            margin-bottom: 15px;
        }
        
        .lib-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(0,0,0,0.15);
            border-color: var(--info);
        }
        
        .lib-card h4 {
            color: var(--secondary);
            margin-bottom: 10px;
            font-size: 1.4rem;
        }
        
        .lib-card p {
            color: #666;
            margin-bottom: 15px;
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        :root {
            --primary: #4361ee;
            --secondary: #3f37c9;
            --success: #4cc9f0;
            --info: #4895ef;
            --warning: #f72585;
            --danger: #e63946;
            --light: #f8f9fa;
            --dark: #212529;
            --bg: #f0f7ff;
            --card-bg: #ffffff;
            --shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
            --unknown: #f87171;
            --known: #fbbf24;
            --mastered: #4ade80;
        }
        
        body {
            background: linear-gradient(135deg, #e0f7fa, #bbdefb);
            min-height: 100vh;
            padding: 20px;
            color: #333;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        
        /* 登录页样式 */
        .login-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
            background: linear-gradient(135deg, #4361ee, #3a0ca3);
            border-radius: 20px;
            padding: 20px;
            box-shadow: var(--shadow);
            color: white;
            text-align: center;
        }
        
        .login-container h1 {
            font-size: 3.5rem;
            margin-bottom: 20px;
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
            color: #ffd166;
        }
        
        .login-container p {
            font-size: 1.2rem;
            margin-bottom: 40px;
            max-width: 600px;
        }
        
        .password-box {
            background: rgba(255, 255, 255, 0.2);
            padding: 30px;
            border-radius: 15px;
            width: 100%;
            max-width: 450px;
            backdrop-filter: blur(10px);
        }
        
        .password-box input {
            width: 100%;
            padding: 15px;
            border-radius: 50px;
            border: none;
            font-size: 1.2rem;
            margin-bottom: 20px;
            text-align: center;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
        }
        
        .password-box button {
            background: #ffd166;
            color: #073b4c;
            border: none;
            padding: 15px 40px;
            border-radius: 50px;
            font-size: 1.2rem;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        }
        
        .password-box button:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 15px rgba(0,0,0,0.3);
        }
        
        /* 主页面样式 */
        .page {
            display: none;
            background-color: white;
            border-radius: 20px;
            box-shadow: var(--shadow);
            overflow: hidden;
            min-height: 90vh;
        }
        
        .header {
            background: linear-gradient(135deg, var(--primary), var(--secondary));
            color: white;
            padding: 20px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            position: relative;
        }
        
        .header h1 {
            font-size: 2.5rem;
            text-shadow: 0 2px 4px rgba(0,0,0,0.3);
        }
        
        .top-right-buttons {
            position: absolute;
            top: 20px;
            right: 20px;
            display: flex;
            gap: 10px;
        }
        
        .back-btn {
            background: rgba(255, 255, 255, 0.2);
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 20px;
            font-size: 1rem;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 5px;
            transition: all 0.3s;
        }
        
        .back-btn:hover {
            background: rgba(255, 255, 255, 0.3);
        }
        
        .refresh-btn {
            background: rgba(255, 255, 255, 0.2);
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 20px;
            font-size: 1rem;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 5px;
            transition: all 0.3s;
        }
        
        .refresh-btn:hover {
            background: rgba(255, 255, 255, 0.3);
        }
        
        .main-menu {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 25px;
            padding: 30px;
        }
        
        .menu-card {
            background: var(--card-bg);
            border-radius: 15px;
            padding: 25px;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s;
            box-shadow: 0 5px 15px rgba(0,0,0,0.08);
            border: 3px solid transparent;
        }
        
        .menu-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 12px 20px rgba(0,0,0,0.15);
            border-color: var(--success);
        }
        
        .menu-card i {
            font-size: 3.5rem;
            margin-bottom: 15px;
            color: var(--primary);
        }
        
        .menu-card h2 {
            color: var(--secondary);
            margin-bottom: 10px;
        }
        
        .menu-card p {
            color: #666;
            font-size: 1rem;
        }
        
        /* 二级页面样式 */
        .sub-header {
            background: linear-gradient(135deg, var(--info), var(--primary));
            color: white;
            padding: 15px 20px;
            display: flex;
            align-items: center;
        }
        
        .content {
            padding: 25px;
            max-height: calc(100vh - 200px);
            overflow-y: auto;
        }
        
        .card {
            background: var(--card-bg);
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 25px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.05);
        }
        
        .card h3 {
            color: var(--secondary);
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 2px solid var(--info);
        }
        
        .btn {
            background: var(--primary);
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 50px;
            font-size: 1rem;
            cursor: pointer;
            transition: all 0.3s;
            margin: 5px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        
        .btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 6px 15px rgba(0,0,0,0.2);
            background: var(--secondary);
        }
        
        .btn-success {
            background: var(--success);
        }
        
        .btn-warning {
            background: var(--warning);
        }
        
        .btn-danger {
            background: var(--danger);
        }
        
        /* 单词学习样式 */
        .word-grid {
    display: grid;
    grid-template-columns: repeat(5, 1fr); /* 修改这里：固定每行5个卡片 */
    gap: 20px;
    margin-top: 20px;
}
        .word-card {
            background: white;
            border-radius: 15px;
            padding: 20px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.05);
            border: 2px solid #e9ecef;
            transition: all 0.3s;
            height: 320px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            position: relative;
             word-wrap: break-word;
    overflow-wrap: break-word;
        }
        
        .word-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        }
        
        .word-card h4 {
            font-size: 1.8rem;
            margin: 15px 0;
            color: var(--secondary);
            cursor: pointer;
             word-break: break-word;
    overflow-wrap: break-word;
        }
        
        .word-info {
            color: #666;
            font-size: 1.1rem;
            margin: 10px 0;
            flex-grow: 1;
            display: flex;
            flex-direction: column;
            justify-content: center;
            word-wrap: break-word;
    overflow-wrap: break-word;
        }
        
        .word-actions {
            display: flex;
            justify-content: center;
            gap: 10px;
            margin-top: 15px;
        }
        
        .action-btn {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            font-size: 1.2rem;
            color: white;
            border: none;
        }
        
        .status-indicator {
            position: absolute;
            top: 10px;
            left: 10px;
            padding: 2px 8px;
            border-radius: 10px;
            font-size: 0.8rem;
            color: white;
        }
        
        .count-indicator {
            position: absolute;
            top: 10px;
            right: 10px;
            font-size: 0.9rem;
            color: #666;
        }
        
        /* 进度条样式 */
        .progress-container {
            width: 100%;
            background: #e9ecef;
            border-radius: 10px;
            margin: 20px 0;
            height: 20px;
        }
        
        .progress-bar {
            height: 100%;
            background: var(--success);
            border-radius: 10px;
            transition: width 0.4s;
        }
        
        /* 复习模式样式 */
        .review-container {
            display: flex;
            flex-wrap: wrap;
            gap: 20px;
            margin-top: 20px;
        }
        
        .review-card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.05);
            border: 2px solid #e9ecef;
            transition: all 0.3s;
            width: calc(50% - 10px);
            min-width: 300px;
            cursor: pointer;
        }
        
        .review-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 20px rgba(0,0,0,0.1);
        }
        
        .review-card i {
            font-size: 3rem;
            color: var(--primary);
            margin-bottom: 15px;
        }
        
        .review-card h3 {
            color: var(--secondary);
            margin-bottom: 10px;
        }
        
        .review-card p {
            color: #666;
        }
        
        /* 答题区域 */
        .quiz-area {
            background: white;
            border-radius: 15px;
            padding: 30px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.05);
            margin: 20px 0;
        }
        
        .quiz-word {
            font-size: 2.5rem;
            color: var(--secondary);
            margin: 20px 0;
            cursor: pointer;
        }
        
        .quiz-options {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 15px;
            margin: 30px 0;
        }
        
        .quiz-option {
            background: var(--light);
            border: 2px solid #ddd;
            border-radius: 10px;
            padding: 15px;
            font-size: 1.2rem;
            cursor: pointer;
            transition: all 0.2s;
        }
        
        .quiz-option:hover {
            background: #e9ecef;
        }
        
        .quiz-option.correct {
            background: #d4edda;
            border-color: #c3e6cb;
        }
        
        .quiz-option.incorrect {
            background: #f8d7da;
            border-color: #f5c6cb;
        }
        
        /* 三级页面样式 - 词库详情 */
        .lib-detail-container {
            display: flex;
            gap: 20px;
            margin-top: 20px;
        }
        
        .unit-list {
            width: 250px;
            background: #f8f9fa;
            border-radius: 15px;
            padding: 15px;
            max-height: 500px;
            overflow-y: auto;
        }
        
        .unit-item {
            padding: 12px;
            border-radius: 10px;
            margin-bottom: 8px;
            cursor: pointer;
            transition: all 0.2s;
        }
        
        .unit-item:hover, .unit-item.active {
            background: #e9ecef;
        }
        
        .word-list-container {
            flex: 1;
            background: white;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.05);
        }
        
        .word-table {
            width: 100%;
            border-collapse: collapse;
        }
        
        .word-table th {
            background: #f1f3f5;
            padding: 12px;
            text-align: left;
        }
        
        .word-table td {
            padding: 12px;
            border-bottom: 1px solid #eee;
        }
        
        /* 筛选区域 */
        .filter-section {
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
            margin-bottom: 20px;
            align-items: center;
        }
        
        .filter-item {
            display: flex;
            flex-direction: column;
            min-width: 200px;
        }
        
        .filter-item label {
            margin-bottom: 5px;
            font-weight: bold;
            color: #555;
        }
        
        .filter-item select, .filter-item input {
            padding: 10px;
            border-radius: 10px;
            border: 1px solid #ddd;
        }
        
        /* 记录卡片 */
        .record-card {
            background: white;
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.05);
        }
        
        .record-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }
        
        .record-title {
            font-size: 1.2rem;
            font-weight: bold;
            color: var(--secondary);
        }
        
        .record-meta {
            display: flex;
            gap: 15px;
            color: #666;
        }
        
        .record-actions {
            display: flex;
            gap: 10px;
        }
        
        /* 艾宾浩斯计划样式 */
        .ebbinghaus-student-list {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        
        .ebbinghaus-student-card {
            background: white;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.05);
            display: flex;
            flex-direction: column;
            gap: 15px;
        }
        
        .ebbinghaus-student-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .ebbinghaus-student-name {
            font-weight: bold;
            font-size: 1.2rem;
            color: var(--secondary);
        }
        
        .ebbinghaus-actions {
            display: flex;
            gap: 10px;
        }
        
        .plan-tabs {
            display: flex;
            gap: 10px;
            margin-bottom: 15px;
        }
        
        .plan-tab {
            padding: 8px 15px;
            border-radius: 20px;
            background: #f1f3f5;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 5px;
        }
        
        .plan-tab.active {
            background: var(--primary);
            color: white;
        }
        
        .plan-calendar {
            margin-top: 20px;
        }
        
        .calendar-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
            gap: 15px;
            margin-top: 15px;
        }
        
        .calendar-day {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 15px;
            text-align: center;
            cursor: pointer;
            transition: all 0.2s;
        }
        
        .calendar-day:hover {
            transform: translateY(-3px);
        }
        
        .calendar-date {
            font-weight: bold;
            margin-bottom: 5px;
            font-size: 0.9rem;
        }
        
        .calendar-status {
            font-size: 0.9rem;
            padding: 3px 8px;
            border-radius: 20px;
            display: inline-block;
            color: white;
        }
        
        .status-complete {
            background: var(--mastered);
        }
        
        .status-incomplete {
            background: var(--unknown);
        }
        
        .status-noclass {
            background: #a0aec0;
        }
        
        .status-leave {
            background: #f6ad55;
        }
        
        /* 词汇状态标记 */
        .word-status {
            display: inline-block;
            padding: 2px 8px;
            border-radius: 10px;
            font-size: 0.8rem;
            margin-top: 5px;
        }
        
        .status-unknown {
            background-color: var(--unknown);
            color: white;
        }
        
        .status-known {
            background-color: var(--known);
            color: white;
        }
        
        .status-mastered {
            background-color: var(--mastered);
            color: white;
        }
        
        /* 学习设置区域 */
        .learning-settings {
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
            margin-bottom: 20px;
            align-items: center;
        }
        
        .setting-group {
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .setting-label {
            font-weight: bold;
            color: #555;
        }
        
        .setting-radio {
            display: flex;
            gap: 10px;
        }
        
        .setting-radio label {
            display: flex;
            align-items: center;
            gap: 5px;
        }
        
        .stats-container {
            display: flex;
            gap: 20px;
            background: #f8f9fa;
            padding: 15px;
            border-radius: 10px;
            margin-top: 10px;
        }
        
        .stat-item {
            text-align: center;
            flex: 1;
        }
        
        .stat-value {
            font-size: 1.5rem;
            font-weight: bold;
            color: var(--secondary);
        }
        
        .stat-label {
            font-size: 0.9rem;
            color: #666;
        }
        
        /* 单词拼写区域样式 */
        .spelling-area {
            display: flex;
            flex-direction: column;
            align-items: center;
            margin: 20px 0;
        }
        
        .spelling-controls {
            display: flex;
            gap: 15px;
            margin-top: 20px;
        }
        
        .spelling-display {
            font-size: 2rem;
            font-weight: bold;
            letter-spacing: 2px;
            background: #f0f4ff;
            padding: 10px 20px;
            border-radius: 10px;
            min-width: 300px;
            text-align: center;
            margin: 15px 0;
            border: 2px solid #c2d1ff;
        }
        
        .letter-tiles {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 10px;
            margin: 20px 0;
            max-width: 500px;
        }
        
        .letter-tile {
            width: 50px;
            height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: var(--primary);
            color: white;
            font-size: 1.5rem;
            font-weight: bold;
            border-radius: 10px;
            cursor: pointer;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            transition: all 0.2s;
        }
        
        .letter-tile:hover {
            transform: translateY(-3px);
            background: var(--secondary);
            box-shadow: 0 6px 8px rgba(0,0,0,0.15);
        }
        
        .spelling-result {
            font-size: 1.2rem;
            font-weight: bold;
            margin: 15px 0;
            min-height: 30px;
            text-align: center;
        }
        
        .spelling-hint {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 15px;
            margin-top: 20px;
            text-align: center;
            display: none;
        }
        
        /* 响应式设计 */
        @media (max-width: 992px) {
            .word-grid {
                grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
            }
            
            .review-card {
                width: 100%;
            }
            
            .lib-detail-container {
                flex-direction: column;
            }
            
            .unit-list {
                width: 100%;
            }
            
            .ebbinghaus-student-list {
                grid-template-columns: 1fr;
            }
            
            .learning-settings {
                flex-direction: column;
                align-items: flex-start;
            }
        }
        
        @media (max-width: 768px) {
            .quiz-options {
                grid-template-columns: 1fr;
            }
            
            .word-grid {
                grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
            }
            
            .record-header {
                flex-direction: column;
                align-items: flex-start;
                gap: 10px;
            }
            
            .record-meta {
                flex-direction: column;
                gap: 5px;
            }
            
            .calendar-grid {
                grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
            }
            
            .stats-container {
                flex-direction: column;
                gap: 10px;
            }
        }
        
        @media (max-width: 480px) {
            .login-container h1 {
                font-size: 2.5rem;
            }
            
            .header h1 {
                font-size: 1.8rem;
            }
            
            .main-menu {
                grid-template-columns: 1fr;
            }
            
            .word-grid {
                grid-template-columns: 1fr;
            }
            
            .letter-tile {
                width: 40px;
                height: 40px;
                font-size: 1.2rem;
            }
        }
        
        /* 模态框样式 */
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.5);
            z-index: 1000;
            justify-content: center;
            align-items: center;
        }
        
        .modal-content {
            background: white;
            border-radius: 15px;
            padding: 25px;
            width: 90%;
            max-width: 600px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            max-height: 90vh;
            overflow-y: auto;
        }
        
        .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
        }
        
        .modal-title {
            font-size: 1.5rem;
            color: var(--secondary);
        }
        
        .close-btn {
            background: none;
            border: none;
            font-size: 1.5rem;
            cursor: pointer;
            color: #666;
        }
        
        .template-format {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 15px;
            margin: 15px 0;
            font-family: monospace;
        }
        
        /* 批量添加区域 */
        .batch-add-area {
            width: 100%;
            height: 200px;
            padding: 10px;
            border-radius: 10px;
            border: 1px solid #ddd;
            font-family: monospace;
            margin: 15px 0;
        }
        
        /* 报告样式 */
        .report-card {
            background: white;
            border-radius: 15px;
            padding: 25px;
            margin: 20px 0;
            box-shadow: 0 5px 15px rgba(0,0,0,0.05);
        }
        
        .report-header {
            text-align: center;
            margin-bottom: 20px;
        }
        
        .report-stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }
        
        .stat-card {
            background: #f8f9fa;
            border-radius: 10px;
            padding: 15px;
            text-align: center;
        }
        
        .word-list {
            margin-top: 20px;
        }
        
        .word-item {
            padding: 10px;
            border-bottom: 1px solid #eee;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        /* 新增计划状态标签 */
        .plan-status-tag {
            padding: 3px 8px;
            border-radius: 10px;
            font-size: 0.8rem;
            margin-left: 10px;
        }
        
        .status-not-started {
            background-color: #a0aec0;
            color: white;
        }
        
        .status-in-progress {
            background-color: var(--known);
            color: white;
        }
        
        .status-completed {
            background-color: var(--mastered);
            color: white;
        }
        
        .plan-actions {
            display: flex;
            gap: 5px;
        }
    </style>
</head>
<body>

    <div class="container">
        <!-- 登录页面 -->
        <div id="loginPage" class="login-container">
            <h1><i class="fas fa-book"></i> 单词带背系统</h1>
            <p>专为中小学生设计的智能单词学习工具，让背单词变得简单有趣！</p>
            
            <div class="password-box">
                <input type="password" id="passwordInput" placeholder="请输入系统密码">
                <button id="loginBtn">进入系统</button>
            </div>
        </div>
        
        <!-- 主页面 -->
        <div id="mainPage" class="page">
            <div class="header">
                <h1><i class="fas fa-book-open"></i> 单词带背系统</h1>
                <div id="userInfo">教育不是注满一桶水，而是点燃一把火。</div>
            </div>
            
            <div class="main-menu">
                <div class="menu-card" onclick="showPage('wordLibPage')">
                    <i class="fas fa-book"></i>
                    <h2>单词库</h2>
                    <p>创建和管理多个词库，导入词汇，增删改查操作</p>
                </div>
                
                <div class="menu-card" onclick="showPage('studentPage')">
                    <i class="fas fa-user-graduate"></i>
                    <h2>学员管理</h2>
                    <p>添加、修改和删除学员信息</p>
                </div>
                
                <div class="menu-card" onclick="showPage('wordStudyPage')">
                    <i class="fas fa-graduation-cap"></i>
                    <h2>单词学习</h2>
                    <p>选择学员和词库，开始单词学习</p>
                </div>
                
                <div class="menu-card" onclick="showPage('reviewPage')">
                    <i class="fas fa-sync-alt"></i>
                    <h2>抗遗忘复习</h2>
                    <p>通过多种方式复习单词，强化记忆效果</p>
                </div>
                 <div class="menu-card" onclick="showPage('ebbinghausPage')">
                    <i class="fas fa-brain"></i>
                    <h2>艾宾浩斯记忆</h2>
                    <p>创建复习计划，强化记忆效果</p>
                </div>
                
                <div class="menu-card" onclick="showPage('recordPage')">
                    <i class="fas fa-history"></i>
                    <h2>学习记录</h2>
                    <p>查看学习历史记录，导出学习报告</p>
                </div>
            </div>
        </div>
        
        <!-- 单词库页面 -->
        <div id="wordLibPage" class="page">
            <div class="header">
                <h1><i class="fas fa-book"></i> 单词库管理</h1>
                <div class="top-right-buttons">
                    <button class="back-btn" onclick="showPage('mainPage')"><i class="fas fa-home"></i> 返回首页</button>
                </div>
            </div>
            
            <div class="content">
                <div class="card">
                    <h3>创建新词库</h3>
                    <input type="text" id="newLibName" placeholder="输入词库名称" style="width:100%; padding:10px; margin-bottom:15px; border-radius:10px; border:1px solid #ddd;">
                    <button class="btn" onclick="createWordLib()"><i class="fas fa-plus"></i> 创建词库</button>
                </div>
                
                <div class="card">
                    <h3>我的词库</h3>
                    <div id="wordLibsContainer" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(250px, 1fr)); gap:15px;">
                        <!-- 词库将通过JS动态生成 -->
                    </div>
                </div>
            </div>
        </div>
        
        <!-- 词库详情页面（三级页面） -->
        <div id="wordLibDetailPage" class="page">
            <div class="header">
                <h1 id="currentLibName">词库详情</h1>
                <div class="top-right-buttons">
                    <button class="back-btn" onclick="showPage('wordLibPage')"><i class="fas fa-arrow-left"></i> 返回词库</button>
                </div>
            </div>
            
            <div class="content">
                <div class="card">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:15px;">
                        <h3>单词管理</h3>
                        <div>
                            <button class="btn" onclick="showImportModal()"><i class="fas fa-file-import"></i> 导入单词</button>
                            <button class="btn" onclick="showBatchAddModal()"><i class="fas fa-plus-circle"></i> 批量添加</button>
                        </div>
                    </div>
                    
                    <div class="lib-detail-container">
                        <div class="unit-list">
                            <h4>单元列表</h4>
                            <div id="unitList">
                                <!-- 单元列表将通过JS动态生成 -->
                            </div>
                        </div>
                        
                        <div class="word-list-container">
                            <h4 id="currentUnitName">单词列表</h4>
                            <table class="word-table">
                                <thead>
                                    <tr>
                                        <th>单词</th>
                                        <th>中文</th>
                                        <th>音标</th>
                                        <th>操作</th>
                                    </tr>
                                </thead>
                                <tbody id="wordList">
                                    <!-- 单词列表将通过JS动态生成 -->
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- 学员管理页面 -->
        <div id="studentPage" class="page">
            <div class="header">
                <h1><i class="fas fa-user-graduate"></i> 学员管理</h1>
                <div class="top-right-buttons">
                    <button class="back-btn" onclick="showPage('mainPage')"><i class="fas fa-home"></i> 返回首页</button>
                </div>
            </div>
            
            <div class="content">
                <div class="card">
                    <h3>添加新学员</h3>
                    <div style="display:grid; grid-template-columns:repeat(auto-fill, minmax(250px, 1fr)); gap:15px;">
                        <input type="text" id="studentName" placeholder="姓名" style="padding:10px; border-radius:10px; border:1px solid #ddd;">
                        <input type="number" id="studentAge" placeholder="年龄" style="padding:10px; border-radius:10px; border:1px solid #ddd;">
                        <input type="text" id="studentGrade" placeholder="年级" style="padding:10px; border-radius:10px; border:1px solid #ddd;">
                        <input type="text" id="studentMaterial" placeholder="教材" style="padding:10px; border-radius:10px; border:1px solid #ddd;">
                    </div>
                    <button class="btn" style="margin-top:15px;" onclick="addStudent()"><i class="fas fa-user-plus"></i> 添加学员</button>
                </div>
                
                <div class="card">
                    <h3>学员列表</h3>
                    <table style="width:100%; border-collapse:collapse;">
                        <thead>
                            <tr style="background:#f1f3f5;">
                                <th style="padding:12px; text-align:left;">姓名</th>
                                <th style="padding:12px; text-align:left;">年龄</th>
                                <th style="padding:12px; text-align:left;">年级</th>
                                <th style="padding:12px; text-align:left;">教材</th>
                                <th style="padding:12px; text-align:left;">操作</th>
                            </tr>
                        </thead>
                        <tbody id="studentsList">
                            <!-- 学员列表将通过JS动态生成 -->
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
        
        <!-- 单词学习页面 -->
        <div id="wordStudyPage" class="page">
            <div class="header">
                <h1><i class="fas fa-graduation-cap"></i> 单词学习</h1>
                <div class="top-right-buttons">
                    <button class="back-btn" onclick="showPage('mainPage')"><i class="fas fa-home"></i> 返回首页</button>
                    <button class="refresh-btn" onclick="refreshLearningPage()"><i class="fas fa-sync-alt"></i> 刷新</button>
                </div>
            </div>
            
            <div class="content">
                <div class="card">
                    <h3>选择学员、词库和单元</h3>
                    <div style="display:flex; flex-wrap:wrap; gap:15px; margin-bottom:20px;">
                        <select id="studentSelect" style="padding:10px 15px; border-radius:10px; border:1px solid #ddd; flex:1; min-width:200px;">
                            <option value="">选择学员</option>
                        </select>
                        
                        <select id="wordLibSelect" style="padding:10px 15px; border-radius:10px; border:1px solid #ddd; flex:1; min-width:200px;">
                            <option value="">选择词库</option>
                        </select>
                        
                        <select id="unitSelect" style="padding:10px 15px; border-radius:10px; border:1px solid #ddd; flex:1; min-width:200px; display:none;">
                            <option value="">选择单元</option>
                        </select>
                        
                        <button class="btn" style="min-width:120px;" onclick="startLearning()"><i class="fas fa-play"></i> 开始学习</button>
                    </div>
                    
                    <div class="learning-settings">
                        <div class="setting-group">
                            <span class="setting-label">词汇情况：</span>
                            <div class="setting-radio">
                                <label><input type="radio" name="wordStatus" value="all" checked> 全部词汇</label>
                                <label><input type="radio" name="wordStatus" value="learned"> 已学词汇</label>
                                <label><input type="radio" name="wordStatus" value="unlearned"> 未学词汇</label>
                            </div>
                        </div>
                        
                        <div class="setting-group">
                            <span class="setting-label">学习数量：</span>
                            <input type="number" id="learnCount" min="1" value="20" style="width:80px; padding:10px; border-radius:10px; border:1px solid #ddd;">
                        </div>
                        
                        <button class="btn" onclick="applyLearningFilter()">应用设置</button>
                    </div>
                    
                    <div class="stats-container">
                        <div class="stat-item">
                            <div class="stat-value" id="totalWordsInfo">0</div>
                            <div class="stat-label">全部词汇</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-value" id="learnedWordsInfo">0</div>
                            <div class="stat-label">已学词汇</div>
                        </div>
                        <div class="stat-item">
                            <div class="stat-value" id="unlearnedWordsInfo">0</div>
                            <div class="stat-label">未学词汇</div>
                        </div>
                    </div>
                </div>
                <div class="card" id="pronunciationSection">
    <h3>发音设置</h3>
    <div class="pronunciation-selector">
        <div class="pronunciation-option active" data-method="webSpeech" onclick="setPronunciationMethod('webSpeech')">
            <i class="fas fa-robot"></i> 系统发音
        </div>
        <div class="pronunciation-option" data-method="youdao" onclick="setPronunciationMethod('youdao')">
            <i class="fas fa-volume-up"></i> 联网发音
        </div>
    </div>
     <!-- 添加日语发音开关 -->
    <button class="jp-pronunciation-switch" id="jpPronunciationToggle" onclick="toggleJapanesePronunciation()">
        <i class="fas fa-language"></i> 
        <span id="jpPronunciationStatus">启用日语发音</span>
    </button>
    <div style="font-size: 0.9rem; color: #666; margin-top: 8px; padding: 8px; background: #f8f9fa; border-radius: 8px;">
        <i class="fas fa-info-circle"></i> 
        启用后点击单词将发音为日语
    </div>
</div>
</div>
                <div class="card" id="progressSection" style="display:none;">
                    <h3>学习进度</h3>
                    <div style="display:flex; justify-content:space-between; margin-bottom:10px;">
                        <div>总词汇: <span id="totalWords">0</span>个</div>
                        <div>已学习: <span id="learnedWords">0</span>个</div>
                        <div>进度: <span id="progressPercent">0</span>%</div>
                    </div>
                    <div class="progress-container">
                        <div class="progress-bar" id="progressBar" style="width:0%"></div>
                    </div>
                </div>
                
                <div class="card" id="wordStudySection" style="display:none;">
                    <h3>单词学习</h3>
                    <div class="word-grid" id="wordGrid">
                        <!-- 单词卡片将通过JS动态生成 -->
                    </div>
                    
                    <button class="btn" style="margin-top:20px; width:100%;" onclick="finishLearning()"><i class="fas fa-check-circle"></i> 完成学习</button>
                </div>
            </div>
        </div>
        <!-- 在文件末尾的模态框部分添加 -->
<!-- 单词详情模态框 -->
<div id="wordDetailModal" class="modal">
    <div class="modal-content" style="max-width: 800px;">
        <div class="modal-header">
            <div class="modal-title">单词详情</div>
            <button class="close-btn" onclick="closeWordDetailModal()">&times;</button>
        </div>
        
        <div class="card">
            <div id="wordDetailContent">
                <!-- 单词详情内容将通过JS动态生成 -->
                <div style="text-align: center; padding: 40px;">
                    <i class="fas fa-spinner fa-spin" style="font-size: 2rem; color: var(--primary);"></i>
                    <p style="margin-top: 15px;">正在加载单词详情...</p>
                </div>
            </div>
        </div>
    </div>
</div>
        <!-- 艾宾浩斯记忆页面 -->
        <div id="ebbinghausPage" class="page">
            <div class="header">
                <h1><i class="fas fa-brain"></i> 艾宾浩斯记忆</h1>
                <div class="top-right-buttons">
                    <button class="back-btn" onclick="showPage('mainPage')"><i class="fas fa-home"></i> 返回首页</button>
                </div>
            </div>
            
            <div class="content">
                <div class="card">
                    <h3>学员复习计划</h3>
                    <div class="ebbinghaus-student-list" id="ebbinghausStudentList">
                        <!-- 学员列表将通过JS动态生成 -->
                    </div>
                </div>
                
                <div class="card" id="ebbinghausPlanSection" style="display:none;">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <h3 id="ebbinghausStudentName">学习计划</h3>
                        <button class="btn" onclick="showCreateEbbinghausModal()"><i class="fas fa-plus"></i> 创建新计划</button>
                    </div>
                    
                    <div class="plan-tabs" id="planTabs">
                        <!-- 计划标签将通过JS动态生成 -->
                    </div>
                    
                    <div class="plan-calendar" id="planCalendar">
                        <!-- 计划内容将通过JS动态生成 -->
                    </div>
                </div>
            </div>
        </div>
        
        <!-- 抗遗忘复习页面 -->
        <div id="reviewPage" class="page">
            <div class="header">
                <h1><i class="fas fa-sync-alt"></i> 抗遗忘复习</h1>
                <div class="top-right-buttons">
                    <button class="back-btn" onclick="showPage('mainPage')"><i class="fas fa-home"></i> 返回首页</button>
                    <button class="refresh-btn" onclick="refreshReviewPage()"><i class="fas fa-sync-alt"></i> 刷新</button>
                </div>
            </div>
            
            <div class="content">
                <div class="card">
                    <h3>选择复习模式</h3>
                    <div class="review-container">
                        <div class="review-card" onclick="showReviewModal('wordToMeaning')">
                            <i class="fas fa-font"></i>
                            <h3>看词选义</h3>
                            <p>根据英文单词选择正确的中文释义</p>
                        </div>
                        
                        <div class="review-card" onclick="showReviewModal('meaningToWord')">
                            <i class="fas fa-language"></i>
                            <h3>看义选词</h3>
                            <p>根据中文释义选择正确的英文单词</p>
                        </div>
                        
                        <div class="review-card" onclick="showReviewModal('soundToWord')">
                            <i class="fas fa-volume-up"></i>
                            <h3>听音选词</h3>
                            <p>根据单词发音选择正确的英文单词</p>
                        </div>
                        
                        <!-- 新增单词拼写卡片 -->
                        <div class="review-card" onclick="showReviewModal('spelling')">
                            <i class="fas fa-spell-check"></i>
                            <h3>单词拼写</h3>
                            <p>听发音拼写单词，强化记忆效果</p>
                        </div>
                        
                        <div class="review-card" onclick="showPage('vocabularyBookPage')">
                            <i class="fas fa-book"></i>
                            <h3>生字本</h3>
                            <p>查看和管理学生的生词本</p>
                        </div>
                    </div>
                </div>
                <div class="card" id="reviewPronunciationSection">
    <h3>发音设置</h3>
    <div class="pronunciation-selector">
        <div class="pronunciation-option active" data-method="webSpeech" onclick="setPronunciationMethod('webSpeech')">
            <i class="fas fa-robot"></i> 系统发音
        </div>
        <div class="pronunciation-option" data-method="youdao" onclick="setPronunciationMethod('youdao')">
            <i class="fas fa-volume-up"></i> 联网发音
        </div>
    </div>
    <!-- 添加日语发音开关 -->
    <button class="jp-pronunciation-switch" id="reviewJpPronunciationToggle" onclick="toggleJapanesePronunciation()">
        <i class="fas fa-language"></i> 
        <span id="reviewJpPronunciationStatus">启用日语发音</span>
    </button>
    <div style="font-size: 0.9rem; color: #666; margin-top: 8px; padding: 8px; background: #f8f9fa; border-radius: 8px;">
        <i class="fas fa-info-circle"></i> 
        启用后点击单词将发音为日语
    </div>
</div>
</div>
                <div class="card" id="quizSection" style="display:none;">
                    <h3>复习测试</h3>
                    <div id="quizArea" class="quiz-area">
                        <!-- 答题区域将通过JS动态生成 -->
                    </div>
                    <div style="display:flex; justify-content:space-between; margin-top:20px;">
                        <div>答题数量: <span id="quizCount">0</span>/<span id="totalQuiz">0</span></div>
                        <div>答对: <span id="correctCount">0</span> 答错: <span id="wrongCount">0</span></div>
                    </div>
                    
                    <button class="btn" style="margin-top:20px; width:100%;" onclick="finishQuiz()"><i class="fas fa-flag-checkered"></i> 完成复习</button>
                </div>
            </div>
        </div>
        
        <!-- 学习记录页面 -->
        <div id="recordPage" class="page">
            <div class="header">
                <h1><i class="fas fa-history"></i> 学习记录</h1>
                <div class="top-right-buttons">
                    <button class="back-btn" onclick="showPage('mainPage')"><i class="fas fa-home"></i> 返回首页</button>
                </div>
            </div>
            
            <div class="content">
                <div class="card">
                    <h3>记录筛选</h3>
                    <div class="filter-section">
                        <div class="filter-item">
                            <label for="recordStudent">学员</label>
                            <select id="recordStudent">
                                <option value="">所有学员</option>
                            </select>
                        </div>
                        
                        <div class="filter-item">
                            <label for="recordType">记录类型</label>
                            <select id="recordType">
                                <option value="">所有类型</option>
                                <option value="learning">单词学习</option>
                                <option value="review">抗遗忘复习</option>
                            </select>
                        </div>
                        
                        <div class="filter-item">
                            <label for="startDate">开始日期</label>
                            <input type="date" id="startDate">
                        </div>
                        
                        <div class="filter-item">
                            <label for="endDate">结束日期</label>
                            <input type="date" id="endDate">
                        </div>
                        
                        <button class="btn" style="align-self:flex-end;" onclick="filterRecords()"><i class="fas fa-filter"></i> 筛选</button>
                    </div>
                </div>
                
                <div class="card">
                    <h3>学习记录列表</h3>
                    <div id="recordList">
                        <!-- 记录列表将通过JS动态生成 -->
                    </div>
                </div>
            </div>
        </div>
        
        <!-- 生字本页面 -->
        <div id="vocabularyBookPage" class="page">
            <div class="header">
                <h1><i class="fas fa-book"></i> 生字本管理</h1>
                <div class="top-right-buttons">
                    <button class="back-btn" onclick="showPage('reviewPage')"><i class="fas fa-arrow-left"></i> 返回复习</button>
                </div>
            </div>
            <div class="content">
                <div class="card">
                    <h3>学生生字本</h3>
                    <div id="vocabBooks">
                        <!-- 生字本列表将通过JS动态生成 -->
                    </div>
                </div>
            </div>
        </div>
        
        <!-- 导入单词模态框 -->
        <div id="importModal" class="modal">
            <div class="modal-content">
                <div class="modal-header">
                    <div class="modal-title">导入单词</div>
                    <button class="close-btn" onclick="closeModal()">&times;</button>
                </div>
                
                <div class="card">
                    <!-- 添加导入格式选择标签 -->
                    <div class="import-tabs">
                        <button class="import-tab active" data-format="excel">Excel格式</button>
                        <button class="import-tab" data-format="txt">TXT格式</button>
                    </div>
                    
                    <!-- Excel格式内容 -->
                    <div class="import-format-content" id="excelFormat" style="display:block;">
                        <h4>Excel格式要求</h4>
                        <p>请使用Excel文件导入，文件格式要求如下：</p>
                        <div class="template-format">
                            单元,英文,中文,音标<br>
                            Unit 1,apple,苹果,/ˈæpl/<br>
                            Unit 1,book,书,/bʊk/<br>
                            Unit 2,computer,电脑,/kəmˈpjuːtər/
                        </div>
                        
                        <button class="btn" style="width:100%; margin:15px 0;" onclick="downloadExcelTemplate()">
                            <i class="fas fa-download"></i> 下载Excel模板
                        </button>
                        
                        <div style="margin:15px 0;">
                            <label>选择Excel文件</label>
                            <input type="file" id="excelFile" accept=".xlsx,.xls" style="width:100%; padding:10px; margin-top:5px;">
                        </div>
                    </div>
                    
                    <!-- TXT格式内容 -->
                    <div class="import-format-content" id="txtFormat" style="display:none;">
                        <h4>TXT格式要求</h4>
                        <p>每行一个单词，格式：单元名称|英文|中文|音标</p>
                        <div class="template-format">
                            Unit 1|apple|苹果|/ˈæpl/<br>
                            Unit 1|book|书|/bʊk/<br>
                            Unit 2|computer|电脑|/kəmˈpjuːtər/
                        </div>
                        
                        <button class="btn" style="width:100%; margin:15px 0;" onclick="downloadTxtTemplate()">
                            <i class="fas fa-download"></i> 下载TXT模板
                        </button>
                        
                        <div style="margin:15px 0;">
                            <label>选择TXT文件</label>
                            <input type="file" id="txtFile" accept=".txt" style="width:100%; padding:10px; margin-top:5px;">
                        </div>
                    </div>
                    
                    <button class="btn" style="width:100%;" onclick="importWords()">
                        <i class="fas fa-upload"></i> 导入单词
                    </button>
                </div>
            </div>
        </div>
        
        <!-- 批量添加单词模态框 -->
        <div id="batchAddModal" class="modal">
            <div class="modal-content">
                <div class="modal-header">
                    <div class="modal-title">批量添加单词</div>
                    <button class="close-btn" onclick="closeModal()">&times;</button>
                </div>
                
                <div class="card">
                    <h4>添加单词</h4>
                    <div style="margin:10px 0;">
                        <label>单元名称</label>
                        <input type="text" id="unitName" placeholder="输入单元名称" style="width:100%; padding:10px; border-radius:10px; border:1px solid #ddd;">
                    </div>
                    
                    <div style="margin:15px 0;">
                        <label>单词列表（每行格式：单词,中文,音标）</label>
                        <textarea class="batch-add-area" placeholder="apple,苹果,/ˈæpl/&#10;book,书,/bʊk/&#10;computer,电脑,/kəmˈpjuːtər/"></textarea>
                    </div>
                    
                    <button class="btn" style="width:100%;" onclick="batchAddWords()"><i class="fas fa-plus"></i> 添加单词</button>
                </div>
            </div>
        </div>
        
        <!-- 复习模式选择模态框 -->
        <div id="reviewModal" class="modal">
            <div class="modal-content">
                <div class="modal-header">
                    <div class="modal-title">开始复习</div>
                    <button class="close-btn" onclick="closeModal()">&times;</button>
                </div>
                
                <div class="card">
                    <h4>选择复习设置</h4>
                    
                    <div style="margin:15px 0;">
                        <label>选择学员</label>
                        <select id="reviewStudent" style="width:100%; padding:10px; border-radius:10px; border:1px solid #ddd;">
                            <option value="">选择学员</option>
                        </select>
                    </div>
                    
                    <div style="margin:15px 0;">
                        <label>词汇来源</label>
                        <div style="display:flex; gap:15px; margin-top:10px;">
                            <label style="display:flex; align-items:center; gap:5px;">
                                <input type="radio" name="reviewSource" value="vocabularyBook" checked> 生词本
                            </label>
                            <label style="display:flex; align-items:center; gap:5px;">
                                <input type="radio" name="reviewSource" value="wordLib"> 单词库
                            </label>
                        </div>
                    </div>
                    
                    <div id="libSelection" style="display:none; margin:15px 0;">
                        <label>选择词库</label>
                        <select id="reviewLib" style="width:100%; padding:10px; border-radius:10px; border:1px solid #ddd; margin-bottom:15px;">
                            <option value="">选择词库</option>
                        </select>
                        
                        <label>选择单元</label>
                        <select id="reviewUnit" style="width:100%; padding:10px; border-radius:10px; border:1px solid #ddd;">
                            <option value="">选择单元</option>
                        </select>
                    </div>
                    
                    <div style="margin:15px 0;">
                        <label>词汇情况</label>
                        <div style="display:flex; gap:10px; margin-top:5px;">
                            <label><input type="radio" name="reviewWordStatus" value="all" checked> 全部词汇</label>
                            <label><input type="radio" name="reviewWordStatus" value="learned"> 已学词汇</label>
                            <label><input type="radio" name="reviewWordStatus" value="unlearned"> 未学词汇</label>
                        </div>
                    </div>
                    
                    <div style="margin:15px 0;">
                        <label>复习数量</label>
                        <input type="number" id="reviewCount" min="1" value="20" style="width:100%; padding:10px; border-radius:10px; border:1px solid #ddd; margin-top:5px;">
                    </div>
                    
                    <button class="btn" id="startReviewBtn" style="width:100%; margin-top:15px;" onclick="startReview()"><i class="fas fa-play"></i> 开始复习</button>
                </div>
            </div>
        </div>
        
        <!-- 创建艾宾浩斯计划模态框 -->
        <div id="ebbinghausModal" class="modal">
            <div class="modal-content">
                <div class="modal-header">
                    <div class="modal-title">创建艾宾浩斯计划</div>
                    <button class="close-btn" onclick="closeModal()">&times;</button>
                </div>
                
                <div class="card">
                    <div style="margin:15px 0;">
                        <label>词库选择</label>
                        <select id="ebbinghausLibSelect" style="width:100%; padding:10px; border-radius:10px; border:1px solid #ddd; margin-top:5px;">
                            <option value="">选择词库</option>
                        </select>
                    </div>
                    
                    <div style="margin:15px 0;">
                        <label>单元选择</label>
                        <select id="ebbinghausUnitSelect" style="width:100%; padding:10px; border-radius:10px; border:1px solid #ddd; margin-top:5px;">
                            <option value="">选择单元</option>
                        </select>
                    </div>
                    
                    <div style="margin:15px 0;">
                        <label>开始日期</label>
                        <input type="date" id="ebbinghausStartDate" style="width:100%; padding:10px; border-radius:10px; border:1px solid #ddd; margin-top:5px;">
                    </div>
                    
                    <button class="btn" id="createEbbinghausBtn" style="width:100%; margin-top:15px;" onclick="createEbbinghausPlan()"><i class="fas fa-calendar-plus"></i> 创建计划</button>
                </div>
            </div>
        </div>
        
        <!-- 学习报告页面 -->
        <div id="reportPage" class="page">
            <div class="header">
                <h1><i class="fas fa-file-pdf"></i> 学习报告</h1>
                <div class="top-right-buttons">
                    <button class="back-btn" id="reportBackBtn"><i class="fas fa-arrow-left"></i> 返回</button>
                    <button class="btn" onclick="exportToPDF()"><i class="fas fa-file-export"></i> 导出PDF</button>
                </div>
            </div>
            <div class="content">
                <div id="reportContent">
                    <!-- 报告内容将通过JS动态生成 -->
                </div>
            </div>
        </div>
    </div>
    
    <script>
        // 系统数据模型
        const systemData = {
            wordLibs: [],
            students: [],
            learningRecords: [],
            vocabularyBooks: {},
            ebbinghausPlans: {},
            currentSession: null,
            currentLib: null,
            currentUnit: null,
            currentEbbinghausStudent: null,
            currentEbbinghausPlan: null
        };
        
        // 初始化系统数据
        function initSystemData() {
            const savedData = localStorage.getItem('wordRecitationSystem');
            if (savedData) {
                try {
                    const parsedData = JSON.parse(savedData);
                    systemData.wordLibs = parsedData.wordLibs || [];
                    systemData.students = parsedData.students || [];
                    systemData.learningRecords = parsedData.learningRecords || [];
                    systemData.vocabularyBooks = parsedData.vocabularyBooks || {};
                    systemData.ebbinghausPlans = parsedData.ebbinghausPlans || {};
                } catch (e) {
                    console.error("解析保存数据时出错:", e);
                    resetSystemData();
                }
            } else {
                resetSystemData();
            }
            
            systemData.currentSession = null;
            systemData.currentLib = null;
            systemData.currentUnit = null;
            systemData.currentEbbinghausStudent = null;
            systemData.currentEbbinghausPlan = null;
            initPronunciationSettings();
        }
        
        function resetSystemData() {
            systemData.wordLibs = [];
            systemData.students = [];
            systemData.learningRecords = [];
            systemData.vocabularyBooks = {};
            systemData.ebbinghausPlans = {};
        }
        
        // 保存系统数据到localStorage
        function saveSystemData() {
            const dataToSave = {
                wordLibs: systemData.wordLibs,
                students: systemData.students,
                learningRecords: systemData.learningRecords,
                vocabularyBooks: systemData.vocabularyBooks,
                ebbinghausPlans: systemData.ebbinghausPlans
            };
            
            localStorage.setItem('wordRecitationSystem', JSON.stringify(dataToSave));
        }
        
        // 密码验证逻辑
        document.getElementById('loginBtn').addEventListener('click', function() {
            const password = document.getElementById('passwordInput').value;
            
            // 简单加密的密码验证
            const encryptedPassword = btoa(String.fromCharCode(...[50, 56, 54, 49]));
            const inputEncrypted = btoa(password);
            
            if (inputEncrypted === encryptedPassword) {
                document.getElementById('loginPage').style.display = 'none';
                document.getElementById('mainPage').style.display = 'block';
                initSystemData();
                renderStudents();
                renderWordLibs();
                populateRecordStudents();
                renderEbbinghausStudents();
            } else {
                alert('密码错误！请输入正确密码');
            }
        });
        
        // 页面导航函数
       function showPage(pageId) {
    const pages = document.querySelectorAll('.page');
    pages.forEach(page => {
        page.style.display = 'none';
    });
    document.getElementById(pageId).style.display = 'block';
    
    // 特殊页面的初始化
    if (pageId === 'studentPage') {
        renderStudents();
    } else if (pageId === 'wordLibPage') {
        renderWordLibs();
    } else if (pageId === 'wordStudyPage') {
        populateStudentSelect();
        populateWordLibSelect();
        // 应用保存的学习设置
        setTimeout(() => {
            applySavedLearningSettings();
            // 确保日语发音按钮状态正确
            updateJapanesePronunciationButtons();
        }, 200);
    } else if (pageId === 'reviewPage') {
        populateReviewStudentSelect();
        // 初始化发音设置
        initPronunciationSettings();
        // 确保日语发音按钮状态正确
        updateJapanesePronunciationButtons();
    } else if (pageId === 'recordPage') {
        populateRecordStudents();
        renderRecords();
    } else if (pageId === 'vocabularyBookPage') {
        renderVocabularyBooks();
    } else if (pageId === 'ebbinghausPage') {
        renderEbbinghausStudents();
    }
    
    // 初始化发音设置（适用于所有页面）
    if (pageId === 'wordStudyPage' || pageId === 'reviewPage') {
        initPronunciationSettings();
        // 确保语音合成已初始化
        initSpeechSynthesis();
    }
}     
        // 渲染学员列表
        function renderStudents() {
            const container = document.getElementById('studentsList');
            container.innerHTML = '';
            
            systemData.students.forEach(student => {
                const row = document.createElement('tr');
                row.style.borderBottom = '1px solid #eee';
                row.innerHTML = `
                    <td style="padding:12px;">${student.name}</td>
                    <td style="padding:12px;">${student.age}</td>
                    <td style="padding:12px;">${student.grade}</td>
                    <td style="padding:12px;">${student.material}</td>
                    <td style="padding:12px;">
                        <button class="btn" onclick="editStudent('${student.id}')">编辑</button>
                        <button class="btn btn-danger" onclick="deleteStudent('${student.id}')">删除</button>
                    </td>
                `;
                container.appendChild(row);
            });
        }
        
        function createWordLib() {
            const name = document.getElementById('newLibName').value;
            if (!name) {
                alert('请输入词库名称');
                return;
            }
            
            const newLib = {
                id: 'lib' + Date.now(),
                name,
                units: []
            };
            
            systemData.wordLibs.push(newLib);
            saveSystemData();
            
            // 修复：创建后立即设置为当前词库
            systemData.currentLib = newLib;
            
            // 修复：跳转到新词库详情页并清空单元列表
            document.getElementById('currentLibName').textContent = newLib.name;
            showPage('wordLibDetailPage');
            document.getElementById('unitList').innerHTML = '';
            document.getElementById('wordList').innerHTML = '<tr><td colspan="4" style="text-align:center; padding:20px; color:#666;">该单元暂无单词</td></tr>';
            
            document.getElementById('newLibName').value = '';
        }
        
        function renderWordLibs() {
            const container = document.getElementById('wordLibsContainer');
            if (!container) return;
            
            container.innerHTML = '';
            
            if (!systemData.wordLibs || systemData.wordLibs.length === 0) {
                container.innerHTML = `
                    <div style="text-align:center; padding:30px; color:#666; background:#f8f9fa; border-radius:10px;">
                        <i class="fas fa-book" style="font-size:2rem; margin-bottom:10px; color:var(--secondary);"></i>
                        <p>暂无词库，请创建新词库</p>
                    </div>
                `;
                return;
            }
            
            systemData.wordLibs.forEach(lib => {
                let totalWords = 0;
                if (lib.units && Array.isArray(lib.units)) {
                    lib.units.forEach(unit => {
                        totalWords += unit.words ? unit.words.length : 0;
                    });
                }
                
                const libCard = document.createElement('div');
                libCard.className = 'lib-card';
                libCard.innerHTML = `
                    <h4>${lib.name}</h4>
                    <p><i class="fas fa-layer-group"></i> ${lib.units?.length || 0} 个单元 | <i class="fas fa-book"></i> ${totalWords} 个单词</p>
                    <div style="display:flex; gap:10px; margin-top:15px;">
                        <button class="btn" onclick="manageWordLib('${lib.id}')">
                            <i class="fas fa-edit"></i> 管理
                        </button>
                        <button class="btn btn-danger" onclick="deleteWordLib('${lib.id}')">
                            <i class="fas fa-trash"></i> 删除
                        </button>
                    </div>
                `;
                container.appendChild(libCard);
            });
        }
        
        // 管理词库
        function manageWordLib(libId) {
            const lib = systemData.wordLibs.find(l => l.id === libId);
            if (!lib) return;
            
            systemData.currentLib = lib;
            document.getElementById('currentLibName').textContent = lib.name;
            showPage('wordLibDetailPage');
            
            // 修复：清空之前显示的单词列表
            document.getElementById('wordList').innerHTML = '';
            
            renderUnitList();
        }
        
        // 删除词库
        function deleteWordLib(libId) {
            if (!confirm('确定要删除这个词库吗？此操作不可恢复。')) return;
            
            systemData.wordLibs = systemData.wordLibs.filter(lib => lib.id !== libId);
            saveSystemData();
            renderWordLibs();
        }
        
        // 渲染单元列表
        function renderUnitList() {
            if (!systemData.currentLib || !Array.isArray(systemData.currentLib.units)) return;
            
            const container = document.getElementById('unitList');
            container.innerHTML = '';
            
            systemData.currentLib.units.forEach((unit, index) => {
                const unitItem = document.createElement('div');
                unitItem.className = 'unit-item';
                unitItem.textContent = unit.name || `单元 ${index + 1}`;
                unitItem.onclick = () => {
                    document.querySelectorAll('.unit-item').forEach(item => {
                        item.classList.remove('active');
                    });
                    unitItem.classList.add('active');
                    renderWordList(unit.name || `单元 ${index + 1}`);
                };
                
                if (index === 0) {
                    unitItem.classList.add('active');
                    renderWordList(unit.name || `单元 ${index + 1}`);
                }
                
                container.appendChild(unitItem);
            });
        }
        
        // 渲染单词列表
        function renderWordList(unitName) {
            if (!systemData.currentLib || !Array.isArray(systemData.currentLib.units)) return;
            
            const unit = systemData.currentLib.units.find(u => u.name === unitName);
            if (!unit) return;
            
            document.getElementById('currentUnitName').textContent = `${unit.name} - 单词列表`;
            
            const container = document.getElementById('wordList');
            container.innerHTML = '';
            
            if (!unit.words || unit.words.length === 0) {
                container.innerHTML = `
                    <tr>
                        <td colspan="4" style="text-align:center; padding:20px; color:#666;">
                            该单元暂无单词
                        </td>
                    </tr>
                `;
                return;
            }
            
            unit.words.forEach(word => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td onclick="speakWord('${word.english}')">${word.english}</td>
                    <td>${word.chinese}</td>
                    <td>${word.phonetic}</td>
                    <td>
                        <button class="btn btn-danger" onclick="deleteWord('${word.id}')">删除</button>
                    </td>
                `;
                container.appendChild(row);
            });
        }
        
        // 删除单词
        function deleteWord(wordId) {
            if (!systemData.currentLib || !Array.isArray(systemData.currentLib.units)) return;
            
            for (const unit of systemData.currentLib.units) {
                if (unit.words && Array.isArray(unit.words)) {
                    const index = unit.words.findIndex(w => w.id === wordId);
                    if (index !== -1) {
                        unit.words.splice(index, 1);
                        saveSystemData();
                        renderWordList(unit.name);
                        return;
                    }
                }
            }
        }
        
        // 显示导入模态框
        function showImportModal() {
            document.getElementById('importModal').style.display = 'flex';
        }
        
        // 显示批量添加模态框
        function showBatchAddModal() {
            document.getElementById('batchAddModal').style.display = 'flex';
        }
        
        // 下载模板函数
        function downloadTemplate() {
            const wb = XLSX.utils.book_new();
            const data = [
                ['单元', '英文', '中文', '音标'],
                ['Unit 1', 'apple', '苹果', '/ˈæpl/'],
                ['Unit 1', 'book', '书', '/bʊk/'],
                ['Unit 2', 'computer', '电脑', '/kəmˈpjuːtər/']
            ];
            const ws = XLSX.utils.aoa_to_sheet(data);
            XLSX.utils.book_append_sheet(wb, ws, '单词模板');
            XLSX.writeFile(wb, '单词导入模板.xlsx');
        }
        // 下载TXT模板函数
function downloadTxtTemplate() {
    const template = `Unit 1|apple|苹果|/ˈæpl/
Unit 1|book|书|/bʊk/
Unit 2|computer|电脑|/kəmˈpjuːtər/`;
    
    const blob = new Blob([template], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = '单词导入模板.txt';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}
        
        // 单词导入函数
        function importWords() {
            const activeFormat = document.querySelector('.import-tab.active').dataset.format;
            if (activeFormat === 'excel') {
            const fileInput = document.querySelector('#importModal input[type="file"]');
            if (!fileInput.files.length) {
                alert('请选择文件');
                return;
            }
            
            const file = fileInput.files[0];
            const reader = new FileReader();
            
            reader.onload = function(e) {
                try {
                    const data = new Uint8Array(e.target.result);
                    const workbook = XLSX.read(data, {type: 'array'});
                    const firstSheetName = workbook.SheetNames[0];
                    const worksheet = workbook.Sheets[firstSheetName];
                    const jsonData = XLSX.utils.sheet_to_json(worksheet, {header:1});
                    
                    let addedCount = 0;
                    for (let i = 1; i < jsonData.length; i++) {
                        const row = jsonData[i];
                        if (row.length < 4) continue;
                        
                        const unitName = row[0] ? String(row[0]).trim() : '';
                        const english = row[1] ? String(row[1]).trim() : '';
                        const chinese = row[2] ? String(row[2]).trim() : '';
                        const phonetic = row[3] ? String(row[3]).trim() : '';
                        
                        if (unitName && english && chinese && phonetic) {
                            let unit = systemData.currentLib.units.find(u => u.name === unitName);
                            if (!unit) {
                                unit = { name: unitName, words: [] };
                                systemData.currentLib.units.push(unit);
                            }
                            
                            unit.words.push({
                                id: 'w' + Date.now() + Math.random().toString(36).substr(2, 5),
                                english,
                                chinese,
                                phonetic
                            });
                            addedCount++;
                        }
                    }
                    
                    saveSystemData();
                    closeModal();
                    renderUnitList();
                    alert(`成功导入${addedCount}个单词`);
                } catch (e) {
                    console.error(e);
                    alert('导入失败，文件格式错误');
                }
            };
            
            reader.readAsArrayBuffer(file);
        
    } else if (activeFormat === 'txt') {
        const fileInput = document.getElementById('txtFile');
        if (!fileInput.files.length) {
            alert('请选择TXT文件');
            return;
        }
        
        const file = fileInput.files[0];
        const reader = new FileReader();
        
        reader.onload = function(e) {
            const content = e.target.result;
            const lines = content.split('\n');
            let addedCount = 0;
            
            for (let i = 0; i < lines.length; i++) {
                const line = lines[i].trim();
                if (!line) continue;
                
                const parts = line.split('|');
                if (parts.length < 4) continue;
                
                const unitName = parts[0].trim();
                const english = parts[1].trim();
                const chinese = parts[2].trim();
                const phonetic = parts[3].trim();
                
                if (unitName && english && chinese && phonetic) {
                    let unit = systemData.currentLib.units.find(u => u.name === unitName);
                    if (!unit) {
                        unit = { name: unitName, words: [] };
                        systemData.currentLib.units.push(unit);
                    }
                    
                    unit.words.push({
                        id: 'w' + Date.now() + Math.random().toString(36).substr(2, 5),
                        english,
                        chinese,
                        phonetic
                    });
                    addedCount++;
                }
            }
            
            saveSystemData();
            closeModal();
            renderUnitList();
            alert(`成功导入${addedCount}个单词`);
        };
        
        reader.readAsText(file);
    }
}
        
        // 标签切换逻辑
document.querySelectorAll('.import-tab').forEach(tab => {
    tab.addEventListener('click', function() {
        // 移除所有active类
        document.querySelectorAll('.import-tab').forEach(t => {
            t.classList.remove('active');
        });
        
        // 添加当前active类
        this.classList.add('active');
        
        // 显示对应的内容
        const format = this.dataset.format;
        document.querySelectorAll('.import-format-content').forEach(content => {
            content.style.display = 'none';
        });
        document.getElementById(`${format}Format`).style.display = 'block';
    });
});
        // 批量添加单词
        function batchAddWords() {
            const unitName = document.getElementById('unitName').value;
            const wordText = document.querySelector('.batch-add-area').value;
            
            if (!unitName || !wordText) {
                alert('请填写单元名称和单词内容');
                return;
            }
            
            if (!systemData.currentLib || !Array.isArray(systemData.currentLib.units)) return;
            
            let unit = systemData.currentLib.units.find(u => u.name === unitName);
            if (!unit) {
                unit = {
                    name: unitName,
                    words: []
                };
                systemData.currentLib.units.push(unit);
            }
            
            const lines = wordText.split('\n');
            let addedCount = 0;
            
            lines.forEach(line => {
                const [english, chinese, phonetic] = line.split(',').map(item => item.trim());
                if (english && chinese && phonetic) {
                    unit.words.push({
                        id: 'w' + Date.now() + Math.random().toString(36).substr(2, 5),
                        english,
                        chinese,
                        phonetic
                    });
                    addedCount++;
                }
            });
            
            saveSystemData();
            closeModal();
            renderUnitList();
            renderWordList(unitName);
            alert(`成功添加${addedCount}个单词到${unitName}单元`);
        }
        
        // 添加学员
        function addStudent() {
            const name = document.getElementById('studentName').value;
            const age = document.getElementById('studentAge').value;
            const grade = document.getElementById('studentGrade').value;
            const material = document.getElementById('studentMaterial').value;
            
            if (!name || !age || !grade || !material) {
                alert('请填写所有学员信息');
                return;
            }
            
            const newStudent = {
                id: 's' + Date.now(),
                name,
                age: parseInt(age),
                grade,
                material
            };
            
            systemData.students.push(newStudent);
            systemData.vocabularyBooks[newStudent.id] = [];
            systemData.ebbinghausPlans[newStudent.id] = []; // 初始化艾宾浩斯计划
            saveSystemData();
            renderStudents();
            populateStudentSelect();
            populateReviewStudentSelect();
            populateRecordStudents();
            renderRecords();
            renderEbbinghausStudents();
            
            // 清空表单
            document.getElementById('studentName').value = '';
            document.getElementById('studentAge').value = '';
            document.getElementById('studentGrade').value = '';
            document.getElementById('studentMaterial').value = '';
        }
        
        // 编辑学员
        function editStudent(studentId) {
            const student = systemData.students.find(s => s.id === studentId);
            if (student) {
                document.getElementById('studentName').value = student.name;
                document.getElementById('studentAge').value = student.age;
                document.getElementById('studentGrade').value = student.grade;
                document.getElementById('studentMaterial').value = student.material;
                
                // 删除原学员
                deleteStudent(studentId);
            }
        }
        
        // 删除学员
        function deleteStudent(studentId) {
            systemData.students = systemData.students.filter(s => s.id !== studentId);
            saveSystemData();
            renderStudents();
            populateStudentSelect();
            populateReviewStudentSelect();
            populateRecordStudents();
            renderEbbinghausStudents();
        }
        
        // 填充学员选择下拉框
        function populateStudentSelect() {
            const select = document.getElementById('studentSelect');
            select.innerHTML = '<option value="">选择学员</option>';
            
            systemData.students.forEach(student => {
                const option = document.createElement('option');
                option.value = student.id;
                option.textContent = student.name;
                select.appendChild(option);
            });
        }
        
        // 填充词库选择下拉框
        function populateWordLibSelect() {
            const select = document.getElementById('wordLibSelect');
            select.innerHTML = '<option value="">选择词库</option>';
            
            systemData.wordLibs.forEach(lib => {
                const option = document.createElement('option');
                option.value = lib.id;
                option.textContent = lib.name;
                select.appendChild(option);
            });
            
            // 监听词库选择变化
            select.onchange = function() {
                const unitSelect = document.getElementById('unitSelect');
                unitSelect.innerHTML = '<option value="">选择单元</option>';
                unitSelect.style.display = 'block';
                
                const selectedLib = systemData.wordLibs.find(lib => lib.id === this.value);
        if (selectedLib && selectedLib.units) {
            // 添加"全部"选项
            const allOption = document.createElement('option');
            allOption.value = '__all__';
            allOption.textContent = '全部单元';
            unitSelect.appendChild(allOption);
            
            selectedLib.units.forEach(unit => {
                const option = document.createElement('option');
                option.value = unit.name;
                option.textContent = unit.name;
                unitSelect.appendChild(option);
            });
        }
    };
}
        
        // 填充复习学员选择下拉框
        function populateReviewStudentSelect() {
            const select = document.getElementById('reviewStudent');
            select.innerHTML = '<option value="">选择学员</option>';
            
            systemData.students.forEach(student => {
                const option = document.createElement('option');
                option.value = student.id;
                option.textContent = student.name;
                select.appendChild(option);
            });
        }
        
        // 填充记录学员选择下拉框
        function populateRecordStudents() {
            const select = document.getElementById('recordStudent');
            select.innerHTML = '<option value="">所有学员</option>';
            
            systemData.students.forEach(student => {
                const option = document.createElement('option');
                option.value = student.id;
                option.textContent = student.name;
                select.appendChild(option);
            });
        }
        
        // 学习设置记忆
const learningSettings = {
    studentId: localStorage.getItem('learningStudentId') || '',
    libId: localStorage.getItem('learningLibId') || '',
    unitName: localStorage.getItem('learningUnitName') || '',
    wordStatus: localStorage.getItem('learningWordStatus') || 'all',
    learnCount: localStorage.getItem('learningCount') || '20'
};

// 保存学习设置
function saveLearningSettings() {
    localStorage.setItem('learningStudentId', learningSettings.studentId);
    localStorage.setItem('learningLibId', learningSettings.libId);
    localStorage.setItem('learningUnitName', learningSettings.unitName);
    localStorage.setItem('learningWordStatus', learningSettings.wordStatus);
    localStorage.setItem('learningCount', learningSettings.learnCount);
}

// 应用保存的学习设置
function applySavedLearningSettings() {
    // 设置学员选择
    if (learningSettings.studentId) {
        document.getElementById('studentSelect').value = learningSettings.studentId;
    }
    
    // 设置词库选择并触发change事件
    if (learningSettings.libId) {
        document.getElementById('wordLibSelect').value = learningSettings.libId;
        // 触发change事件来加载单元
        const event = new Event('change');
        document.getElementById('wordLibSelect').dispatchEvent(event);
        
        // 延迟设置单元选择，确保单元已加载
        setTimeout(() => {
            if (learningSettings.unitName) {
                document.getElementById('unitSelect').value = learningSettings.unitName;
            }
        }, 100);
    }
    
    // 设置词汇情况
    if (learningSettings.wordStatus) {
        document.querySelector(`input[name="wordStatus"][value="${learningSettings.wordStatus}"]`).checked = true;
    }
    
    // 设置学习数量
    if (learningSettings.learnCount) {
        document.getElementById('learnCount').value = learningSettings.learnCount;
    }
    
    // 更新词汇统计
    updateWordCountInfo();
}

// 更新学习设置
function updateLearningSettings() {
    learningSettings.studentId = document.getElementById('studentSelect').value;
    learningSettings.libId = document.getElementById('wordLibSelect').value;
    learningSettings.unitName = document.getElementById('unitSelect').value;
    learningSettings.wordStatus = document.querySelector('input[name="wordStatus"]:checked').value;
    learningSettings.learnCount = document.getElementById('learnCount').value;
    
    saveLearningSettings();
}

        // 开始学习
        function startLearning() {
    const studentId = document.getElementById('studentSelect').value;
    const libId = document.getElementById('wordLibSelect').value;
    const unitName = document.getElementById('unitSelect').value;
    
    if (!studentId || !libId || !unitName) {
        alert('请选择学员、词库和单元');
        return;
    }
    
    // 更新学习设置
    updateLearningSettings();
    
    
    const student = systemData.students.find(s => s.id === studentId);
    const wordLib = systemData.wordLibs.find(l => l.id === libId);
    
    let words = [];
    
    // 处理"全部单元"选项
    if (unitName === '__all__') {
        // 获取词库所有单元的单词
        if (wordLib && wordLib.units) {
            wordLib.units.forEach(unit => {
                if (unit.words) {
                    words = words.concat(unit.words);
                }
            });
        }
    } else {
        // 获取特定单元的单词
        const unit = wordLib?.units?.find(u => u.name === unitName);
        words = unit?.words || [];
    }
    
    if (!student || !wordLib || words.length === 0) {
        alert('数据错误，请重试');
        return;
    }
    
            
            // 获取词汇筛选设置
            const wordStatus = document.querySelector('input[name="wordStatus"]:checked').value;
            const learnCount = parseInt(document.getElementById('learnCount').value);
            
            // 根据筛选设置过滤单词
            words = filterWordsByStatus(words, studentId, wordStatus);
             // 随机打乱单词顺序（重要修改）
    words = shuffleArray(words);
            
            // 限制学习数量
            words = words.slice(0, learnCount);
            
            // 显示学习区域
            document.getElementById('progressSection').style.display = 'block';
            document.getElementById('wordStudySection').style.display = 'block';
            
            // 更新进度
            document.getElementById('totalWords').textContent = words.length;
            document.getElementById('learnedWords').textContent = 0;
            document.getElementById('progressPercent').textContent = 0;
            document.getElementById('progressBar').style.width = '0%';
            
            // 渲染单词卡片
            renderWordCards(words, studentId);
            
            // 设置当前学习会话
            systemData.currentSession = {
                type: 'learning',
                studentId,
                libId,
                unitName,
                words: words.map(word => ({...word})), // 创建副本
                learnedCount: 0,
                startTime: new Date().toISOString()
            };
        }
        
        // 根据状态过滤单词
        function filterWordsByStatus(words, studentId, status) {
            if (status === 'all') return [...words];
            
            return words.filter(word => {
                const record = getLearningRecord(studentId, word.id);
                const isLearned = record.count > 0;
                
                if (status === 'learned') return isLearned;
                if (status === 'unlearned') return !isLearned;
                
                return true;
            });
        }
        
        // 更新词汇统计信息
        function updateWordCountInfo() {
            const studentId = document.getElementById('studentSelect').value;
            const libId = document.getElementById('wordLibSelect').value;
            const unitName = document.getElementById('unitSelect').value;
            
            if (!studentId || !libId || !unitName) return;
            
            const wordLib = systemData.wordLibs.find(l => l.id === libId);
            const unit = wordLib?.units?.find(u => u.name === unitName);
            const words = unit?.words || [];
            
            let totalCount = words.length;
            let learnedCount = 0;
            let unlearnedCount = 0;
            
            words.forEach(word => {
                const record = getLearningRecord(studentId, word.id);
                if (record.count > 0) {
                    learnedCount++;
                } else {
                    unlearnedCount++;
                }
            });
            
            document.getElementById('totalWordsInfo').textContent = totalCount;
            document.getElementById('learnedWordsInfo').textContent = learnedCount;
            document.getElementById('unlearnedWordsInfo').textContent = unlearnedCount;
        }
        
        // 应用学习筛选
        function applyLearningFilter() {
            updateLearningSettings();
    updateWordCountInfo();
        }
        
        // 渲染单词卡片
        // 修改 renderWordCards 函数
function renderWordCards(words, studentId) {
    const container = document.getElementById('wordGrid');
    container.innerHTML = '';
    
    // 获取当前发音设置
    const isJapaneseMode = pronunciationSettings.japaneseEnabled;
    
    words.forEach(word => {
        // 获取该学生对当前单词的学习记录
        const learningRecord = getLearningRecord(studentId, word.id);
        const count = learningRecord?.count || 0;
        const status = learningRecord?.status || 'unknown';
        
        let statusText = '';
        let statusClass = '';
        
        if (status === 'unknown') {
            statusText = '不认识';
            statusClass = 'status-unknown';
        } else if (status === 'known') {
            statusText = '认识';
            statusClass = 'status-known';
        } else if (status === 'mastered') {
            statusText = '掌握';
            statusClass = 'status-mastered';
        }
        
        const card = document.createElement('div');
        card.className = 'word-card';
        card.innerHTML = `
            <div class="status-indicator ${statusClass}">${statusText}</div>
            <div class="count-indicator">${count}次</div>
            <h4 onclick="speakCurrentWord('${word.english}')">
                ${word.english}
                <div class="pronunciation-hint">
                    ${isJapaneseMode ? 
                        '<i class="fas fa-language" style="color:#dc3545;"></i> 点击发音日语' : 
                        '<i class="fas fa-volume-up" style="color:#4361ee;"></i> 点击发音英语'}
                </div>
            </h4>
            <div class="word-info" style="display:none;">
                <div>${word.phonetic}</div>
                <div>${word.chinese}</div>
            </div>
            <div class="word-actions">
                <div class="action-btn" style="background:var(--info);" onclick="toggleWordInfo(this)">
                    <i class="fas fa-eye"></i>
                </div>
                <div class="action-btn" style="background:var(--success);" onclick="markWord(this, '${word.id}', true)">
                    <i class="fas fa-check"></i>
                </div>
                <div class="action-btn" style="background:var(--danger);" onclick="markWord(this, '${word.id}', false)">
                    <i class="fas fa-times"></i>
                </div>
                <div class="action-btn" style="background:var(--warning);" onclick="showWordDetail('${word.english}')">
                    <i class="fas fa-info"></i>
                </div>
            </div>
        `;
        container.appendChild(card);
    });
}
        
        // 获取学习记录
        function getLearningRecord(studentId, wordId) {
            if (!systemData.learningRecords) systemData.learningRecords = [];
            
            // 查找该学生对该单词的学习记录
            for (const record of systemData.learningRecords) {
                if (record.studentId === studentId && record.wordId === wordId) {
                    return record;
                }
            }
            
            // 没有记录则创建新记录
            const newRecord = {
                id: 'lr' + Date.now(),
                studentId,
                wordId,
                count: 0,
                status: 'unknown'
            };
            
            systemData.learningRecords.push(newRecord);
            return newRecord;
        }
        
        // 更新学习记录
        function updateLearningRecord(studentId, wordId, known) {
            const record = getLearningRecord(studentId, wordId);
            
            // 更新学习次数
            record.count += 1;
            
            // 更新学习状态
            if (!known) {
                // 点击"不认识"按钮
                record.status = 'unknown';
            } else {
                // 点击"认识"按钮
                if (record.count >= 6) {
                    record.status = 'mastered';
                } else if (record.count > 0) {
                    record.status = 'known';
                }
            }
            
            saveSystemData();
            return record;
        }
        
        // 显示/隐藏单词信息
        function toggleWordInfo(btn) {
            const card = btn.closest('.word-card');
            const info = card.querySelector('.word-info');
            info.style.display = info.style.display === 'none' ? 'flex' : 'none';
        }
        
        // 标记单词
        function markWord(btn, wordId, known) {
            const card = btn.closest('.word-card');
            
            if (!systemData.currentSession) return;
            
            const studentId = systemData.currentSession.studentId;
            
            // 更新学习记录
            const record = updateLearningRecord(studentId, wordId, known);
            
            // 更新UI
            const statusElement = card.querySelector('.status-indicator');
            const countElement = card.querySelector('.count-indicator');
            
            if (record.status === 'unknown') {
                statusElement.textContent = '不认识';
                statusElement.className = 'status-indicator status-unknown';
                card.style.borderColor = '#e63946';
                card.style.backgroundColor = '#fff0f0';
            } else if (record.status === 'known') {
                statusElement.textContent = '认识';
                statusElement.className = 'status-indicator status-known';
                card.style.borderColor = '#fbbf24';
                card.style.backgroundColor = '#fffbeb';
            } else if (record.status === 'mastered') {
                statusElement.textContent = '掌握';
                statusElement.className = 'status-indicator status-mastered';
                card.style.borderColor = '#4ade80';
                card.style.backgroundColor = '#f0fdf4';
            }
            
            countElement.textContent = `${record.count}次`;
            
            // 更新学习进度
            if (systemData.currentSession) {
                // 更新进度计数
                const learnedWords = systemData.currentSession.words.filter(w => {
                    const record = getLearningRecord(studentId, w.id);
                    return record.count > 0;
                }).length;
                
                systemData.currentSession.learnedCount = learnedWords;
                
                // 更新UI
                const totalWords = parseInt(document.getElementById('totalWords').textContent);
                const percent = Math.round((learnedWords / totalWords) * 100);
                
                document.getElementById('learnedWords').textContent = learnedWords;
                document.getElementById('progressPercent').textContent = percent;
                document.getElementById('progressBar').style.width = `${percent}%`;
            }
            
            // 添加到生词本（如果不认识）
            if (!known) {
                const vocabBook = systemData.vocabularyBooks[studentId] || [];
                const word = systemData.currentSession.words.find(w => w.id === wordId);
                
                // 检查是否已在生词本中
                if (word && !vocabBook.some(w => w.id === wordId)) {
                    vocabBook.push({
                        ...word,
                        correctCount: 0
                    });
                    systemData.vocabularyBooks[studentId] = vocabBook;
                    saveSystemData();
                }
            }
            
            // 禁用按钮
            const actionBtns = card.querySelectorAll('.action-btn');
            actionBtns.forEach(btn => {
                btn.style.opacity = '0.5';
                btn.style.pointerEvents = 'none';
            });
        }
        
        // 完成学习
        function finishLearning() {
              // 处理艾宾浩斯复习的情况
    if (systemData.currentSession && systemData.currentSession.type === 'ebbinghaus_review') {
        const session = systemData.currentSession;
        const studentId = session.studentId;
        const planId = session.planId;
        const reviewDate = session.reviewDate;
        
        const plans = systemData.ebbinghausPlans[studentId] || [];
        const plan = plans.find(p => p.id === planId);
        
        if (plan) {
            // 更新该日期的状态为已完成
            plan.statusPerDate[reviewDate] = 'complete';
            // 重新计算整个计划的状态
            plan.status = calculatePlanStatus(plan);
            saveSystemData();
            
            // 提示用户
            alert('复习完成！');
            
            // 跳转回艾宾浩斯计划页面并刷新
            showPage('ebbinghausPage');
            renderPlanTabs();
        } else {
            alert('计划数据错误');
        }
        
        // 重置当前会话
        systemData.currentSession = null;
        return;
    }

            if (!systemData.currentSession || systemData.currentSession.type !== 'learning') {
                alert('没有正在进行的学习会话');
                return;
            }
            
            // 创建学习记录
            const student = systemData.students.find(s => s.id === systemData.currentSession.studentId);
            const wordLib = systemData.wordLibs.find(l => l.id === systemData.currentSession.libId);
            
            if (!student || !wordLib) {
                alert('数据错误，无法创建记录');
                return;
            }
            
            // 计算认识和不认识的单词数量
            let knownCount = 0;
            let unknownCount = 0;
            
            for (const word of systemData.currentSession.words) {
                const record = getLearningRecord(systemData.currentSession.studentId, word.id);
                if (record.status === 'known' || record.status === 'mastered') {
                    knownCount++;
                } else {
                    unknownCount++;
                }
            }
            
            const record = {
                id: 'rec' + Date.now(),
                type: 'learning',
                studentId: systemData.currentSession.studentId,
                libId: systemData.currentSession.libId,
                unitName: systemData.currentSession.unitName,
                date: new Date().toISOString(),
                words: systemData.currentSession.words.map(word => {
                    const record = getLearningRecord(systemData.currentSession.studentId, word.id);
                    return {
                        id: word.id,
                        english: word.english,
                        phonetic: word.phonetic,
                        chinese: word.chinese,
                        status: record.status,
                        count: record.count
                    };
                }),
                totalWords: systemData.currentSession.words.length,
                learnedWords: systemData.currentSession.learnedCount,
                knownCount: knownCount,
                unknownCount: unknownCount
            };
            
            systemData.learningRecords.push(record);
            saveSystemData();
            
            // 显示学习报告
            showLearningReport(record);
        }
        
        // 显示学习报告
        function showLearningReport(record) {
            const student = systemData.students.find(s => s.id === record.studentId);
            const wordLib = systemData.wordLibs.find(l => l.id === record.libId);
            
            if (!student || !wordLib) {
                alert('数据错误，无法显示报告');
                return;
            }
            
            let reportHTML = `
                <div class="report-card">
                    <div class="report-header">
                        <h2>单词学习报告</h2>
                        <p>${student.name} | ${new Date(record.date).toLocaleString()}</p>
                        <p>词库: ${wordLib.name} - ${record.unitName}</p>
                    </div>
                    
                    <div class="report-stats">
                        <div class="stat-card">
                            <h3>${record.totalWords}</h3>
                            <p>总词汇量</p>
                        </div>
                        <div class="stat-card">
                            <h3>${record.learnedWords}</h3>
                            <p>已学习词汇</p>
                        </div>
                        <div class="stat-card">
                            <h3>${record.knownCount}</h3>
                            <p>认识词汇</p>
                        </div>
                        <div class="stat-card">
                            <h3>${record.unknownCount}</h3>
                            <p>不认识词汇</p>
                        </div>
                    </div>
                    
                    <h3>词汇列表</h3>
                    <div class="word-list">
            `;
            
            record.words.forEach(word => {
                let statusText = '';
                let statusClass = '';
                
                if (word.status === 'unknown') {
                    statusText = '不认识';
                    statusClass = 'status-unknown';
                } else if (word.status === 'known') {
                    statusText = '认识';
                    statusClass = 'status-known';
                } else if (word.status === 'mastered') {
                    statusText = '掌握';
                    statusClass = 'status-mastered';
                }
                
                reportHTML += `
                    <div class="word-item">
                        <div onclick="speakWord('${word.english}')">
                            <strong>${word.english}</strong>
                            <div>${word.phonetic} | ${word.chinese}</div>
                        </div>
                        <div>
                            <span class="${statusClass}" style="padding: 3px 8px; border-radius: 10px;">${statusText}</span>
                            <div style="color:#666; margin-top:5px;">学习次数: ${word.count}</div>
                        </div>
                    </div>
                `;
            });
            
            reportHTML += `
                    </div>
                </div>
            `;
            
            document.getElementById('reportContent').innerHTML = reportHTML;
            
            // 设置返回按钮
            document.getElementById('reportBackBtn').onclick = function() {
                showPage('wordStudyPage');
            };
            
            showPage('reportPage');
        }
        
        // 渲染艾宾浩斯学生列表
        function renderEbbinghausStudents() {
            const container = document.getElementById('ebbinghausStudentList');
            if (!container) return;
            
            container.innerHTML = '';
            
            systemData.students.forEach(student => {
                const plans = systemData.ebbinghausPlans[student.id] || [];
                
                const card = document.createElement('div');
                card.className = 'ebbinghaus-student-card';
                card.innerHTML = `
                    <div class="ebbinghaus-student-header">
                        <div class="ebbinghaus-student-name">${student.name}</div>
                        <div class="ebbinghaus-actions">
                            <button class="btn" onclick="viewEbbinghausPlans('${student.id}')">
                                <i class="fas fa-eye"></i> 查看计划
                            </button>
                        </div>
                    </div>
                    <div>已有计划: ${plans.length}个</div>
                `;
                
                container.appendChild(card);
            });
        }
        
        // 查看艾宾浩斯计划
        function viewEbbinghausPlans(studentId) {
            const student = systemData.students.find(s => s.id === studentId);
            if (!student) return;
            
            systemData.currentEbbinghausStudent = studentId;
            document.getElementById('ebbinghausStudentName').textContent = `${student.name} 的复习计划`;
            document.getElementById('ebbinghausPlanSection').style.display = 'block';
            
            // 渲染计划标签
            renderPlanTabs();
        }
        
        // 渲染计划标签
        function renderPlanTabs() {
            const container = document.getElementById('planTabs');
            container.innerHTML = '';
            
            const plans = systemData.ebbinghausPlans[systemData.currentEbbinghausStudent] || [];
            
            plans.forEach((plan, index) => {
                const tab = document.createElement('div');
                tab.className = 'plan-tab';
                tab.innerHTML = `
                    <span>计划 ${index + 1}</span>
                    <i class="fas fa-trash" onclick="deleteEbbinghausPlan('${plan.id}')"></i>
                `;
                tab.onclick = (e) => {
                    if (e.target.tagName === 'I') return; // 防止点击删除图标时切换标签
                    
                    document.querySelectorAll('.plan-tab').forEach(t => {
                        t.classList.remove('active');
                    });
                    tab.classList.add('active');
                    renderEbbinghausPlan(plan);
                };
                
                if (index === 0) {
                    tab.classList.add('active');
                    renderEbbinghausPlan(plan);
                }
                
                container.appendChild(tab);
            });
        }
        
        // 渲染艾宾浩斯计划
        function renderEbbinghausPlan(plan) {
            const container = document.getElementById('planCalendar');
            container.innerHTML = '';
            
            if (!plan || !plan.reviewDates || plan.reviewDates.length === 0) {
                container.innerHTML = '<div style="text-align:center; padding:20px; color:#666;">该计划没有复习安排</div>';
                return;
            }
            
            // 显示计划信息
            const lib = systemData.wordLibs.find(l => l.id === plan.libId);
            const unit = lib?.units?.find(u => u.name === plan.unitName);
            
            const infoHtml = `
                <div style="margin: 15px 0; background: #f8f9fa; padding: 15px; border-radius: 10px;">
                    <h4>计划信息</h4>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-top: 10px;">
                        <div>
                            <strong>词库:</strong> <span>${lib?.name || '未知'}</span>
                        </div>
                        <div>
                            <strong>单元:</strong> <span>${plan.unitName}</span>
                        </div>
                        <div>
                            <strong>词汇量:</strong> <span>${unit?.words?.length || 0}个</span>
                        </div>
                        <div>
                            <strong>开始日期:</strong> <span>${formatDate(plan.startDate)}</span>
                        </div>
                        <div>
                            <strong>状态:</strong> 
                            <span class="plan-status-tag status-${plan.status}">
                                ${plan.status === 'not-started' ? '未开始' : 
                                  plan.status === 'in-progress' ? '进行中' : '已完成'}
                            </span>
                        </div>
                    </div>
                </div>
            `;
            
            container.innerHTML = infoHtml;
            
            // 创建日历网格容器
            const calendarGrid = document.createElement('div');
            calendarGrid.className = 'calendar-grid';
            container.appendChild(calendarGrid);
            
            // 状态顺序
            const statusOrder = ['incomplete', 'complete', 'noclass', 'leave'];
            
            plan.reviewDates.forEach(dateStr => {
                const date = new Date(dateStr);
                let status = plan.statusPerDate[dateStr] || 'incomplete';
                
                const dayCard = document.createElement('div');
                dayCard.className = 'calendar-day';
                dayCard.innerHTML = `
                    <div class="calendar-date">${formatDate(dateStr)}</div>
                    <div class="calendar-status status-${status}" id="status-${dateStr}">
                        ${status === 'complete' ? '已完成' : 
                          status === 'incomplete' ? '未完成' : 
                          status === 'noclass' ? '无课' : 
                          '请假'}
                    </div>
                `;
                
                if (status === 'incomplete') {
                    const reviewBtn = document.createElement('button');
                    reviewBtn.className = 'btn';
                    reviewBtn.style.marginTop = '10px';
                    reviewBtn.style.width = '100%';
                    reviewBtn.innerHTML = '<i class="fas fa-play"></i> 开始复习';
                    reviewBtn.onclick = () => startEbbinghausReview(plan, dateStr);
                    dayCard.appendChild(reviewBtn);
                }
                
                calendarGrid.appendChild(dayCard);
            });
        }
        
        // 计算计划状态
        function calculatePlanStatus(plan) {
            const today = new Date();
            today.setHours(0, 0, 0, 0);
            
            // 如果计划还没有开始
            const startDate = new Date(plan.startDate);
            if (today < startDate) {
                return 'not-started';
            }
            
            // 检查是否所有复习日期都已完成
            const allCompleted = Object.values(plan.statusPerDate).every(status => status === 'complete');
            if (allCompleted) {
                return 'completed';
            }
            
            // 检查是否有复习日期已过但未完成
            const hasOverdue = plan.reviewDates.some(dateStr => {
                const reviewDate = new Date(dateStr);
                return reviewDate < today && plan.statusPerDate[dateStr] !== 'complete';
            });
            
            return hasOverdue ? 'in-progress' : 'not-started';
        }
        
        // 删除艾宾浩斯计划
        function deleteEbbinghausPlan(planId) {
            if (!confirm('确定要删除这个计划吗？此操作不可恢复。')) return;
            
            const studentId = systemData.currentEbbinghausStudent;
            if (!studentId || !systemData.ebbinghausPlans[studentId]) return;
            
            systemData.ebbinghausPlans[studentId] = systemData.ebbinghausPlans[studentId].filter(p => p.id !== planId);
            saveSystemData();
            
            // 刷新计划列表
            renderPlanTabs();
        }
        
        // 显示创建艾宾浩斯计划模态框
        function showCreateEbbinghausModal() {
            populateEbbinghausLibSelect();
            document.getElementById('ebbinghausStartDate').valueAsDate = new Date();
            document.getElementById('ebbinghausModal').style.display = 'flex';
        }
        
        // 填充艾宾浩斯词库选择下拉框
        function populateEbbinghausLibSelect() {
            const select = document.getElementById('ebbinghausLibSelect');
            select.innerHTML = '<option value="">选择词库</option>';
            
            systemData.wordLibs.forEach(lib => {
                const option = document.createElement('option');
                option.value = lib.id;
                option.textContent = lib.name;
                select.appendChild(option);
            });
            
            // 为词库选择添加change事件
            document.getElementById('ebbinghausLibSelect').addEventListener('change', function() {
                const libId = this.value;
                const unitSelect = document.getElementById('ebbinghausUnitSelect');
                unitSelect.innerHTML = '<option value="">选择单元</option>';
                
                if (libId) {
                    const lib = systemData.wordLibs.find(l => l.id === libId);
                    if (lib && lib.units) {
                        lib.units.forEach(unit => {
                            const option = document.createElement('option');
                            option.value = unit.name;
                            option.textContent = unit.name;
                            unitSelect.appendChild(option);
                        });
                    }
                }
            });
        }
        
        // 创建艾宾浩斯计划
        function createEbbinghausPlan() {
            const studentId = systemData.currentEbbinghausStudent;
            const libId = document.getElementById('ebbinghausLibSelect').value;
            const unitName = document.getElementById('ebbinghausUnitSelect').value;
            const startDate = document.getElementById('ebbinghausStartDate').value;
            
            if (!studentId || !libId || !unitName || !startDate) {
                alert('请填写所有必填信息');
                return;
            }
            
            const lib = systemData.wordLibs.find(l => l.id === libId);
            if (!lib) {
                alert('词库不存在');
                return;
            }
            
            const unit = lib.units.find(u => u.name === unitName);
            if (!unit || !unit.words || unit.words.length === 0) {
                alert('该单元没有单词');
                return;
            }
            
            const start = new Date(startDate);
            if (isNaN(start.getTime())) {
                alert('无效的开始日期');
                return;
            }
            
            // 艾宾浩斯遗忘曲线复习日期（第1天、第2天、第4天、第7天、第15天、第30天）
            const reviewDays = [1, 2, 4, 7, 15, 30];
            const reviewDates = reviewDays.map(day => {
                const date = new Date(start);
                date.setDate(start.getDate() + day);
                return date.toISOString().split('T')[0];
            });
            
            // 创建计划
            const plan = {
                id: 'p' + Date.now(),
                libId,
                unitName,
                words: [...unit.words], // 复制单词列表
                startDate: start.toISOString().split('T')[0],
                reviewDates: reviewDates,
                statusPerDate: {},
                status: 'not-started'
            };
            
            // 初始化复习状态
            reviewDates.forEach(date => {
                plan.statusPerDate[date] = 'incomplete';
            });
            
            // 更新计划状态
            plan.status = calculatePlanStatus(plan);
            
            // 确保学习计划数组存在
            if (!systemData.ebbinghausPlans[studentId]) {
                systemData.ebbinghausPlans[studentId] = [];
            }
            
            systemData.ebbinghausPlans[studentId].push(plan);
            saveSystemData();
            closeModal();
            
            // 刷新计划列表
            renderPlanTabs();
            
            alert(`成功创建艾宾浩斯计划，包含${reviewDates.length}次复习`);
        }
        
        // 开始艾宾浩斯复习
        function startEbbinghausReview(plan, dateStr) {
            const studentId = systemData.currentEbbinghausStudent;
            const student = systemData.students.find(s => s.id === studentId);
            
            if (!student) return;
            
            // 获取需要复习的单词（学习次数在1-5次之间的）
            const reviewWords = [];
            
            for (const word of plan.words) {
                const record = getLearningRecord(studentId, word.id);
                if (record.count > 0 && record.count < 6) {
                    reviewWords.push({
                        ...word,
                        record: record
                    });
                }
            }
            
            if (reviewWords.length === 0) {
                alert('没有需要复习的单词！');
                return;
            }
            
            // 设置当前复习会话
            systemData.currentSession = {
                type: 'ebbinghaus_review',
                studentId,
                planId: plan.id,
                reviewDate: dateStr,
                words: shuffleArray(reviewWords),
                currentIndex: 0,
                startTime: new Date().toISOString()
            };
            
            // 显示复习界面
            showPage('wordStudyPage');
            document.getElementById('progressSection').style.display = 'block';
            document.getElementById('wordStudySection').style.display = 'block';
            
            // 更新进度
            document.getElementById('totalWords').textContent = reviewWords.length;
            document.getElementById('learnedWords').textContent = 0;
            document.getElementById('progressPercent').textContent = 0;
            document.getElementById('progressBar').style.width = '0%';
            
            // 渲染单词卡片
            renderWordCards(reviewWords, studentId);
        }
        
        // 显示复习模态框
        function showReviewModal(reviewType) {
            document.getElementById('reviewModal').style.display = 'flex';
            document.getElementById('startReviewBtn').dataset.type = reviewType;
            
            // 填充词库选择
            const reviewLibSelect = document.getElementById('reviewLib');
            reviewLibSelect.innerHTML = '<option value="">选择词库</option>';
            
            systemData.wordLibs.forEach(lib => {
                const option = document.createElement('option');
                option.value = lib.id;
                option.textContent = lib.name;
                reviewLibSelect.appendChild(option);
            });
            
            // 为词库选择添加change事件
            document.getElementById('reviewLib').addEventListener('change', function() {
    const libId = this.value;
    const unitSelect = document.getElementById('reviewUnit');
    unitSelect.innerHTML = '<option value="">选择单元</option>';
    
    if (libId) {
        const lib = systemData.wordLibs.find(l => l.id === libId);
        if (lib && lib.units) {
            // 添加"全部单元"选项
            const allOption = document.createElement('option');
            allOption.value = '__all__';
            allOption.textContent = '全部单元';
            unitSelect.appendChild(allOption);
            
            lib.units.forEach(unit => {
                const option = document.createElement('option');
                option.value = unit.name;
                option.textContent = unit.name;
                unitSelect.appendChild(option);
            });
        }
    }
});
            // 监听词汇来源变化
            document.querySelectorAll('input[name="reviewSource"]').forEach(radio => {
                radio.addEventListener('change', function() {
                    document.getElementById('libSelection').style.display = 
                        this.value === 'wordLib' ? 'block' : 'none';
                });
            });
        }
        
        // 显示单词详情模态框
// 显示单词详情模态框 - 修复函数名
function showWordDetail(word) {
    document.getElementById('wordDetailModal').style.display = 'flex';
    fetchWordDetails(word);
}

// 关闭单词详情模态框
function closeWordDetailModal() {
    document.getElementById('wordDetailModal').style.display = 'none';
}

// 使用Datamuse API获取单词信息（包含例句）
// 优化Datamuse API数据解析，按分类展示
async function fetchWordDetails(word) {
    const contentElement = document.getElementById('wordDetailContent');
    
    // 显示加载中
    contentElement.innerHTML = `
        <div class="word-detail-loading">
            <i class="fas fa-spinner fa-spin" style="font-size: 2rem;"></i>
            <p style="margin-top: 15px;">正在查询 "${word}" 的详细信息...</p>
        </div>
    `;

    try {
        // 并行获取多种分类数据
        const [definitionsData, synonymsData, antonymsData, rhymesData, relatedAdjectives, relatedNouns, triggeredBy, follows] = await Promise.all([
            // 释义和词频
            fetch(`https://api.datamuse.com/words?sp=${word}&md=d,f&max=10`).then(r => r.ok ? r.json() : []),
            // 同义词
            fetch(`https://api.datamuse.com/words?rel_syn=${word}&max=8`).then(r => r.ok ? r.json() : []),
            // 反义词
            fetch(`https://api.datamuse.com/words?rel_ant=${word}&max=8`).then(r => r.ok ? r.json() : []),
            // 押韵词
            fetch(`https://api.datamuse.com/words?rel_rhy=${word}&max=6`).then(r => r.ok ? r.json() : []),
            // 相关形容词
            fetch(`https://api.datamuse.com/words?rel_jjb=${word}&max=6`).then(r => r.ok ? r.json() : []),
            // 相关名词
            fetch(`https://api.datamuse.com/words?rel_jja=${word}&max=6`).then(r => r.ok ? r.json() : []),
            // 常见搭配（触发词）
            fetch(`https://api.datamuse.com/words?rel_trg=${word}&max=6`).then(r => r.ok ? r.json() : []),
            // 常见后续词
            fetch(`https://api.datamuse.com/words?rel_bga=${word}&max=6`).then(r => r.ok ? r.json() : [])
        ]);

        const wordData = {
            word: word,
            meanings: [],
            synonyms: [],
            antonyms: [],
            rhymes: [],
            relatedAdjectives: [],
            relatedNouns: [],
            commonTriggers: [],
            commonFollowers: [],
            frequency: 0
        };

        // 处理释义数据
        if (definitionsData && definitionsData.length > 0) {
            const mainWord = definitionsData[0];
            
            // 获取词频
            if (mainWord.tags) {
                const freqTag = mainWord.tags.find(tag => tag.startsWith('f:'));
                if (freqTag) {
                    wordData.frequency = parseFloat(freqTag.split(':')[1]) || 0;
                }
            }
            
            // 处理释义
            if (mainWord.defs && Array.isArray(mainWord.defs)) {
                mainWord.defs.forEach((def, index) => {
                    if (index < 8) { // 最多显示8个释义
                        const parts = def.split('\t');
                        if (parts.length >= 2) {
                            wordData.meanings.push({
                                partOfSpeech: getPartOfSpeech(parts[0]),
                                definition: parts[1],
                                fullDefinition: def
                            });
                        }
                    }
                });
            }
        }

        // 处理同义词
        if (synonymsData && synonymsData.length > 0) {
            wordData.synonyms = synonymsData.map(item => ({
                word: item.word,
                score: item.score || 0
            })).slice(0, 8);
        }

        // 处理反义词
        if (antonymsData && antonymsData.length > 0) {
            wordData.antonyms = antonymsData.map(item => ({
                word: item.word,
                score: item.score || 0
            })).slice(0, 8);
        }

        // 处理押韵词
        if (rhymesData && rhymesData.length > 0) {
            wordData.rhymes = rhymesData.map(item => item.word).slice(0, 6);
        }

        // 处理相关形容词
        if (relatedAdjectives && relatedAdjectives.length > 0) {
            wordData.relatedAdjectives = relatedAdjectives.map(item => item.word).slice(0, 6);
        }

        // 处理相关名词
        if (relatedNouns && relatedNouns.length > 0) {
            wordData.relatedNouns = relatedNouns.map(item => item.word).slice(0, 6);
        }

        // 处理常见触发词（搭配）
        if (triggeredBy && triggeredBy.length > 0) {
            wordData.commonTriggers = triggeredBy.map(item => item.word).slice(0, 6);
        }

        // 处理常见后续词
        if (follows && follows.length > 0) {
            wordData.commonFollowers = follows.map(item => item.word).slice(0, 6);
        }

        renderDatamuseDetails(word, wordData);
        
    } catch (error) {
        console.error('获取单词详情失败:', error);
        renderBasicWordDetails(word);
    }
}

// 词性缩写转换
function getPartOfSpeech(abbr) {
    const posMap = {
        'n': '名词',
        'v': '动词',
        'adj': '形容词',
        'adv': '副词',
        'prep': '介词',
        'conj': '连词',
        'pron': '代词',
        'interj': '感叹词',
        'art': '冠词',
        'num': '数词'
    };
    return posMap[abbr] || abbr;
}

// 渲染Datamuse分类数据
// 渲染Datamuse分类数据（添加斜线分隔符）
function renderDatamuseDetails(word, data) {
    const contentElement = document.getElementById('wordDetailContent');
    
    // 词频显示
    let frequencyHTML = '';
    if (data.frequency > 0) {
        const frequencyPercent = (data.frequency * 100).toFixed(1);
        frequencyHTML = `
            <div class="word-detail-item">
                <strong>词频:</strong> 
                <span style="color: var(--primary); font-weight: bold;">${frequencyPercent}%</span>
                <div style="display: inline-block; width: 120px; height: 8px; background: #e9ecef; border-radius: 4px; margin-left: 10px; vertical-align: middle;">
                    <div style="width: ${Math.min(frequencyPercent, 100)}%; height: 100%; background: var(--success); border-radius: 4px;"></div>
                </div>
                <small style="color: #666; margin-left: 10px;">(基于语料库统计)</small>
            </div>
        `;
    }
    
    // 释义部分 - 按词性分组
    let meaningsHTML = '';
    if (data.meanings && data.meanings.length > 0) {
        // 按词性分组
        const meaningsByPOS = {};
        data.meanings.forEach(meaning => {
            if (!meaningsByPOS[meaning.partOfSpeech]) {
                meaningsByPOS[meaning.partOfSpeech] = [];
            }
            meaningsByPOS[meaning.partOfSpeech].push(meaning);
        });
        
        meaningsHTML = `
            <div class="word-detail-section">
                <h4><i class="fas fa-book"></i> 释义</h4>
                ${frequencyHTML}
                ${Object.entries(meaningsByPOS).map(([pos, meanings]) => `
                    <div style="margin: 15px 0;">
                        <h5 style="color: var(--secondary); margin-bottom: 8px;">
                            <i class="fas fa-tag"></i> ${pos}
                        </h5>
                        ${meanings.map((meaning, index) => `
                            <div class="word-detail-item">
                                <div><strong>${index + 1}.</strong> ${meaning.definition}</div>
                            </div>
                        `).join('')}
                    </div>
                `).join('')}
            </div>
        `;
    }
    
    // 同义词部分 - 添加斜线分隔符
    let synonymsHTML = '';
    if (data.synonyms && data.synonyms.length > 0) {
        synonymsHTML = `
            <div class="word-detail-section">
                <h4><i class="fas fa-exchange-alt"></i> 同义词</h4>
                <div class="word-detail-item">
                    ${data.synonyms.map((synonym, index) => 
                        `<span class="word-tag" onclick="showWordDetail('${synonym.word}')" title="关联度: ${synonym.score}">
                            ${synonym.word}
                        </span>${index < data.synonyms.length - 1 ? ' / ' : ''}`
                    ).join('')}
                </div>
            </div>
        `;
    }
    
    // 反义词部分 - 添加斜线分隔符
    let antonymsHTML = '';
    if (data.antonyms && data.antonyms.length > 0) {
        antonymsHTML = `
            <div class="word-detail-section">
                <h4><i class="fas fa-not-equal"></i> 反义词</h4>
                <div class="word-detail-item">
                    ${data.antonyms.map((antonym, index) => 
                        `<span class="word-tag" onclick="showWordDetail('${antonym.word}')" title="关联度: ${antonym.score}">
                            ${antonym.word}
                        </span>${index < data.antonyms.length - 1 ? ' / ' : ''}`
                    ).join('')}
                </div>
            </div>
        `;
    }
    
    // 押韵词部分 - 添加斜线分隔符
    let rhymesHTML = '';
    if (data.rhymes && data.rhymes.length > 0) {
        rhymesHTML = `
            <div class="word-detail-section">
                <h4><i class="fas fa-music"></i> 押韵词</h4>
                <div class="word-detail-item">
                    ${data.rhymes.map((rhyme, index) => 
                        `<span class="word-tag" onclick="showWordDetail('${rhyme}')">${rhyme}</span>${index < data.rhymes.length - 1 ? ' / ' : ''}`
                    ).join('')}
                </div>
            </div>
        `;
    }
    
    // 相关词汇部分 - 添加斜线分隔符
    let relatedHTML = '';
    const relatedSections = [];
    
    if (data.relatedAdjectives && data.relatedAdjectives.length > 0) {
        relatedSections.push(`
            <div>
                <strong>相关形容词:</strong>
                ${data.relatedAdjectives.map((adj, index) => 
                    `<span class="word-tag" onclick="showWordDetail('${adj}')">${adj}</span>${index < data.relatedAdjectives.length - 1 ? ' / ' : ''}`
                ).join('')}
            </div>
        `);
    }
    
    if (data.relatedNouns && data.relatedNouns.length > 0) {
        relatedSections.push(`
            <div style="margin-top: 8px;">
                <strong>相关名词:</strong>
                ${data.relatedNouns.map((noun, index) => 
                    `<span class="word-tag" onclick="showWordDetail('${noun}')">${noun}</span>${index < data.relatedNouns.length - 1 ? ' / ' : ''}`
                ).join('')}
            </div>
        `);
    }
    
    if (data.commonTriggers && data.commonTriggers.length > 0) {
        relatedSections.push(`
            <div style="margin-top: 8px;">
                <strong>常见搭配:</strong>
                ${data.commonTriggers.map((trigger, index) => 
                    `<span class="word-tag" onclick="showWordDetail('${trigger}')">${trigger}</span>${index < data.commonTriggers.length - 1 ? ' / ' : ''}`
                ).join('')}
            </div>
        `);
    }
    
    if (data.commonFollowers && data.commonFollowers.length > 0) {
        relatedSections.push(`
            <div style="margin-top: 8px;">
                <strong>常见后续词:</strong>
                ${data.commonFollowers.map((follower, index) => 
                    `<span class="word-tag" onclick="showWordDetail('${follower}')">${follower}</span>${index < data.commonFollowers.length - 1 ? ' / ' : ''}`
                ).join('')}
            </div>
        `);
    }
    
    if (relatedSections.length > 0) {
        relatedHTML = `
            <div class="word-detail-section">
                <h4><i class="fas fa-link"></i> 相关词汇</h4>
                <div class="word-detail-item">
                    ${relatedSections.join('')}
                </div>
            </div>
        `;
    }
    
    contentElement.innerHTML = `
        <div class="word-detail-header">
            <div class="word-detail-word" onclick="speakWord('${word}')">
                ${word}
                <i class="fas fa-volume-up" style="font-size: 1.5rem; margin-left: 10px; cursor: pointer;"></i>
            </div>
        </div>
        ${meaningsHTML}
        ${synonymsHTML}
        ${antonymsHTML}
        ${rhymesHTML}
        ${relatedHTML}
        <div style="text-align: center; margin-top: 20px; color: #666; font-size: 0.9rem;">
            <i class="fas fa-database"></i> 词汇关系网
        </div>
    `;
}
// 方法2: 使用Words API（通过公共CORS代理）
async function fetchWithWordsAPI(word) {
    // 使用公共CORS代理
    const proxyUrl = 'https://cors-anywhere.herokuapp.com/';
    const apiUrl = `https://wordsapiv1.p.rapidapi.com/words/${encodeURIComponent(word)}`;
    
    const response = await fetch(proxyUrl + apiUrl, {
        method: 'GET',
        headers: {
            'X-Requested-With': 'XMLHttpRequest',
            // 注意：Words API需要密钥，这里使用演示密钥（可能有频率限制）
            'X-RapidAPI-Key': 'demo-key-for-testing', // 实际使用时需要申请免费密钥
            'X-RapidAPI-Host': 'wordsapiv1.p.rapidapi.com'
        }
    });
    
    if (!response.ok) {
        throw new Error(`Words API请求失败: ${response.status}`);
    }
    
    const data = await response.json();
    return parseWordsAPIData(data);
}

// 解析Words API数据
function parseWordsAPIData(data) {
    const result = {
        word: data.word,
        pronunciation: {},
        meanings: [],
        examples: []
    };
    
    // 获取发音
    if (data.pronunciation) {
        if (typeof data.pronunciation === 'string') {
            result.pronunciation.default = data.pronunciation;
        } else if (typeof data.pronunciation === 'object') {
            result.pronunciation = data.pronunciation;
        }
    }
    
    // 获取释义
    if (data.results) {
        data.results.forEach((resultItem, index) => {
            result.meanings.push({
                partOfSpeech: resultItem.partOfSpeech || 'n.',
                definition: resultItem.definition || '暂无释义'
            });
            
            // 收集例句
            if (resultItem.examples && resultItem.examples.length > 0) {
                resultItem.examples.forEach(example => {
                    result.examples.push({
                        english: example,
                        chinese: translateExample(example)
                    });
                });
            }
        });
    }
    
    return result;
}

// 方法3: 使用Datamuse API（完全免费，无需密钥）
async function fetchWithDatamuseAPI(word) {
    // 获取单词的释义
    const definitionResponse = await fetch(`https://api.datamuse.com/words?sp=${encodeURIComponent(word)}&md=d&max=1`);
    const definitionData = await definitionResponse.json();
    
    // 获取单词的例句
    const exampleResponse = await fetch(`https://api.datamuse.com/words?sp=${encodeURIComponent(word)}&md=e&max=3`);
    const exampleData = await exampleResponse.json();
    
    return parseDatamuseData(word, definitionData, exampleData);
}

// 解析Datamuse API数据
function parseDatamuseData(word, definitionData, exampleData) {
    const result = {
        word: word,
        pronunciation: {},
        meanings: [],
        examples: []
    };
    
    // 处理释义数据
    if (definitionData && definitionData.length > 0 && definitionData[0].defs) {
        definitionData[0].defs.forEach((def, index) => {
            if (index < 3) { // 只取前3个释义
                const parts = def.split('\t');
                if (parts.length >= 2) {
                    result.meanings.push({
                        partOfSpeech: parts[0] || 'n.',
                        definition: parts[1]
                    });
                }
            }
        });
    }
    
    // 处理例句数据
    if (exampleData && exampleData.length > 0) {
        exampleData.forEach(item => {
            if (item.defs && item.defs.length > 0) {
                item.defs.forEach(def => {
                    const parts = def.split('\t');
                    if (parts.length >= 2) {
                        result.examples.push({
                            english: parts[1],
                            chinese: translateExample(parts[1])
                        });
                    }
                });
            }
        });
    }
    
    // 如果没有找到数据，添加默认信息
    if (result.meanings.length === 0) {
        result.meanings.push({
            partOfSpeech: 'n.',
            definition: '暂无详细释义'
        });
    }
    
    if (result.examples.length === 0) {
        result.examples.push({
            english: `This is an example sentence with the word "${word}".`,
            chinese: `这是一个包含单词"${word}"的例句。`
        });
    }
    
    return result;
}

// 简单的例句翻译函数（可以使用免费的翻译API）
function translateExample(englishText) {
    // 这里可以实现简单的翻译逻辑
    // 由于翻译API通常需要密钥，这里返回占位符
    return `"${englishText}" 的中文翻译`;
}

// 渲染单词详情
function renderWordDetails(word, data) {
    const contentElement = document.getElementById('wordDetailContent');
    
    let pronunciationHTML = '';
    if (data.pronunciation) {
        if (data.pronunciation.uk && data.pronunciation.us) {
            pronunciationHTML = `
                <div class="word-detail-phonetic">
                    <strong>英:</strong> ${data.pronunciation.uk} 
                    <strong>美:</strong> ${data.pronunciation.us}
                </div>
            `;
        } else if (data.pronunciation.default) {
            pronunciationHTML = `
                <div class="word-detail-phonetic">
                    <strong>音标:</strong> ${data.pronunciation.default}
                </div>
            `;
        }
    }
    
    let meaningsHTML = '';
    if (data.meanings && data.meanings.length > 0) {
        meaningsHTML = `
            <div class="word-detail-section">
                <h4><i class="fas fa-book"></i> 释义</h4>
                ${data.meanings.map(meaning => `
                    <div class="word-detail-item">
                        <strong>${meaning.partOfSpeech}</strong> ${meaning.definition}
                    </div>
                `).join('')}
            </div>
        `;
    }
    
    let examplesHTML = '';
    if (data.examples && data.examples.length > 0) {
        examplesHTML = `
            <div class="word-detail-section">
                <h4><i class="fas fa-comment"></i> 例句</h4>
                ${data.examples.map(example => `
                    <div class="word-detail-item">
                        <div>${example.english}</div>
                        <div class="word-detail-example">${example.chinese}</div>
                    </div>
                `).join('')}
            </div>
        `;
    }
    
    contentElement.innerHTML = `
        <div class="word-detail-header">
            <div class="word-detail-word" onclick="speakWord('${word}')">
                ${word}
                <i class="fas fa-volume-up" style="font-size: 1.5rem; margin-left: 10px;"></i>
            </div>
            ${pronunciationHTML}
        </div>
        ${meaningsHTML}
        ${examplesHTML}
        <div style="text-align: center; margin-top: 20px; color: #666; font-size: 0.9rem;">
            <i class="fas fa-database"></i> 数据来源: Free Dictionary API
        </div>
    `;
}

// 渲染基本单词信息（降级方案）
function renderBasicWordDetails(word) {
    const contentElement = document.getElementById('wordDetailContent');
    
    contentElement.innerHTML = `
        <div class="word-detail-header">
            <div class="word-detail-word" onclick="speakWord('${word}')">
                ${word}
                <i class="fas fa-volume-up" style="font-size: 1.5rem; margin-left: 10px;"></i>
            </div>
        </div>
        <div class="word-detail-section">
            <h4><i class="fas fa-info-circle"></i> 基本信息</h4>
            <div class="word-detail-item">
                <strong>提示:</strong> 无法获取该单词的详细信息
            </div>
            <div class="word-detail-item">
                <strong>建议:</strong> 请检查网络连接或稍后重试
            </div>
        </div>
        <div class="word-detail-section">
            <h4><i class="fas fa-lightbulb"></i> 学习建议</h4>
            <div class="word-detail-item">
                您可以将这个单词添加到词库中，并手动补充释义和例句。
            </div>
        </div>
    `;
}
// 通用的CORS代理函数
async function fetchWithCorsProxy(url, options = {}) {
    const proxyUrl = 'https://api.allorigins.win/raw?url=';
    const response = await fetch(proxyUrl + encodeURIComponent(url), options);
    return response;
}

        // 关闭模态框
        function closeModal() {
            document.getElementById('importModal').style.display = 'none';
            document.getElementById('batchAddModal').style.display = 'none';
            document.getElementById('reviewModal').style.display = 'none';
            document.getElementById('ebbinghausModal').style.display = 'none';
             document.getElementById('wordDetailModal').style.display = 'none'; // 新增
        }
        
        // 开始复习
        function startReview() {
            closeModal();
            
            const studentId = document.getElementById('reviewStudent').value;
            const source = document.querySelector('input[name="reviewSource"]:checked').value;
            const reviewType = document.getElementById('startReviewBtn').dataset.type;
            const wordStatus = document.querySelector('input[name="reviewWordStatus"]:checked').value;
            const reviewCount = parseInt(document.getElementById('reviewCount').value);
            
            if (!studentId) {
                alert('请选择学员');
                return;
            }
            
            let words = [];
            
            if (source === 'vocabularyBook') {
                // 修复：确保从生字本获取词汇
                words = [...(systemData.vocabularyBooks[studentId] || [])];
            } else {
                // 使用词库中的单词
                const libId = document.getElementById('reviewLib').value;
                const unitName = document.getElementById('reviewUnit').value;
                
                if (!libId || !unitName) {
                    alert('请选择词库和单元');
                    return;
                }
                
                const wordLib = systemData.wordLibs.find(l => l.id === libId);
              // 处理"全部单元"选项
        if (unitName === '__all__') {
            // 获取词库所有单元的单词
            if (wordLib && wordLib.units) {
                wordLib.units.forEach(unit => {
                    if (unit.words) {
                        words = words.concat(unit.words);
                    }
                });
            }
        } else {
            // 获取特定单元的单词
            if (wordLib && wordLib.units) {
                const unit = wordLib.units.find(u => u.name === unitName);
                if (unit && unit.words) {
                    words = [...unit.words];
                }
            }
        }
    }
    
            
            // 修复：检查词汇是否有效
            if (!words || words.length === 0) {
                alert('没有可复习的单词');
                return;
            }
            
            // 根据词汇状态过滤
            words = filterWordsByStatus(words, studentId, wordStatus);
            
           
             // 随机打乱单词顺序（重要修改）
    words = shuffleArray(words);
    
    // 限制复习数量（随机抽取）
    words = words.slice(0, reviewCount);
            
            // 设置当前复习会话
            systemData.currentSession = {
                type: 'review',
                reviewType,
                studentId,
                words: shuffleArray(words),
                currentIndex: 0,
                correctCount: 0,
                wrongCount: 0,
                wordResults: new Array(words.length).fill(false), // 新增：记录每个单词的答题结果
                startTime: new Date().toISOString()
            };
            
            // 显示答题区域
            document.getElementById('quizSection').style.display = 'block';
            
            // 开始第一个问题
            startNextQuestion();
        }
        
        // 开始下一个问题
        function startNextQuestion() {
            const session = systemData.currentSession;
            if (!session || session.currentIndex >= session.words.length) {
                finishQuiz();
                return;
            }
            
            const currentWord = session.words[session.currentIndex];
            
            // 更新进度
            document.getElementById('quizCount').textContent = session.currentIndex + 1;
            document.getElementById('totalQuiz').textContent = session.words.length;
            document.getElementById('correctCount').textContent = session.correctCount;
            document.getElementById('wrongCount').textContent = session.wrongCount;
            
            // 根据复习类型生成问题
            switch(session.reviewType) {
                case 'wordToMeaning':
                    renderWordToMeaningQuiz(currentWord, session.words);
                    break;
                case 'meaningToWord':
                    renderMeaningToWordQuiz(currentWord, session.words);
                    break;
                case 'soundToWord':
                    renderSoundToWordQuiz(currentWord, session.words);
                    break;
                case 'spelling':
                    renderSpellingQuiz(currentWord);
                    break;
            }
        }
        
        // 渲染"看词选义"问题
        // 修改 renderWordToMeaningQuiz 函数
function renderWordToMeaningQuiz(word, currentWords) {
    const quizArea = document.getElementById('quizArea');
    
    // 获取当前发音设置
    const isJapaneseMode = pronunciationSettings.japaneseEnabled;
    
    // 生成错误选项（从当前单元中）
    const options = generateWrongOptions(word, 1, currentWords, 3);
    // 将正确答案插入到随机位置
    const correctPosition = Math.floor(Math.random() * (options.length + 1));
    options.splice(correctPosition, 0, word.chinese);
    
    let optionsHTML = '';
    options.forEach((option, index) => {
        optionsHTML += `
            <div class="quiz-option" onclick="checkAnswer(${index}, '${option.replace(/'/g, "\\'")}', '${word.chinese.replace(/'/g, "\\'")}')">
                ${option}
            </div>
        `;
    });
    
    quizArea.innerHTML = `
        <div class="quiz-word" onclick="speakCurrentWord('${word.english.replace(/'/g, "\\'")}')">
            ${word.english}
            <div style="margin-top: 10px; font-size: 0.9rem; color: #666;">
                ${isJapaneseMode ? 
                    '<i class="fas fa-language" style="color:#dc3545;"></i> 点击发音日语' : 
                    '<i class="fas fa-volume-up" style="color:#4361ee;"></i> 点击发音英语'}
            </div>
        </div>
        <div class="quiz-options">
            ${optionsHTML}
        </div>
    `;
}

// 修改 renderMeaningToWordQuiz 函数
function renderMeaningToWordQuiz(word, currentWords) {
    const quizArea = document.getElementById('quizArea');
    
    // 获取当前发音设置
    const isJapaneseMode = pronunciationSettings.japaneseEnabled;
    
    // 生成错误选项（从当前单元中）
    const options = generateWrongOptions(word, 0, currentWords, 3);
    // 将正确答案插入到随机位置
    const correctPosition = Math.floor(Math.random() * (options.length + 1));
    options.splice(correctPosition, 0, word.english);
    
    let optionsHTML = '';
    options.forEach((option, index) => {
        optionsHTML += `
            <div class="quiz-option" onclick="checkAnswer(${index}, '${option.replace(/'/g, "\\'")}', '${word.english.replace(/'/g, "\\'")}')">
                ${option}
            </div>
        `;
    });
    
    quizArea.innerHTML = `
        <div class="quiz-word">
            ${word.chinese}
            <div style="margin-top: 10px; font-size: 0.9rem; color: #666;">
                选择正确的英文单词
            </div>
        </div>
        <div class="quiz-options">
            ${optionsHTML}
        </div>
        <div style="margin-top: 15px; text-align: center;">
            <button class="btn" onclick="speakCurrentWord('${word.english}')" style="font-size: 0.9rem;">
                <i class="fas ${isJapaneseMode ? 'fa-language' : 'fa-volume-up'}"></i>
                ${isJapaneseMode ? '听日语发音' : '听英语发音'}
            </button>
        </div>
    `;
}

// 修改 renderSoundToWordQuiz 函数
function renderSoundToWordQuiz(word, currentWords) {
    const quizArea = document.getElementById('quizArea');
    
    // 获取当前发音设置
    const isJapaneseMode = pronunciationSettings.japaneseEnabled;
    
    // 生成错误选项（从当前单元中）
    const options = generateWrongOptions(word, 0, currentWords, 3);
    // 将正确答案插入到随机位置
    const correctPosition = Math.floor(Math.random() * (options.length + 1));
    options.splice(correctPosition, 0, word.english);
    
    let optionsHTML = '';
    options.forEach((option, index) => {
        optionsHTML += `
            <div class="quiz-option" onclick="checkAnswer(${index}, '${option.replace(/'/g, "\\'")}', '${word.english.replace(/'/g, "\\'")}')">
                ${option}
            </div>
        `;
    });
    
    quizArea.innerHTML = `
        <div class="quiz-word" onclick="speakCurrentWord('${word.english.replace(/'/g, "\\'")}')">
            <i class="fas fa-volume-up" style="font-size: 3rem; color: ${isJapaneseMode ? '#dc3545' : 'var(--primary)'};"></i>
            <div style="margin-top: 10px; font-size: 1.2rem;">
                点击图标听${isJapaneseMode ? '日语' : '英语'}发音
            </div>
        </div>
        <div class="quiz-options">
            ${optionsHTML}
        </div>
    `;
}

// 修改 renderSpellingQuiz 函数
function renderSpellingQuiz(word) {
    const quizArea = document.getElementById('quizArea');
    
    // 获取当前发音设置
    const isJapaneseMode = pronunciationSettings.japaneseEnabled;
    
    // 获取单词字母并打乱顺序
    const letters = word.english.split('');
    const shuffledLetters = shuffleArray([...letters]);
    
    let letterTilesHTML = '';
    shuffledLetters.forEach((letter, index) => {
        letterTilesHTML += `
            <div class="letter-tile" onclick="addLetterToSpelling('${letter}')">
                ${letter}
            </div>
        `;
    });
    
    quizArea.innerHTML = `
        <div class="spelling-area">
            <div class="quiz-word" onclick="speakCurrentWord('${word.english}')">
                <i class="fas fa-volume-up" style="font-size: 2rem; color: ${isJapaneseMode ? '#dc3545' : 'var(--primary)'};"></i>
                <div style="margin-top: 10px; font-size: 1rem;">
                    点击听${isJapaneseMode ? '日语' : '英语'}发音
                </div>
            </div>
            
            <div class="spelling-display" id="spellingDisplay"></div>
            
            <div class="letter-tiles">
                ${letterTilesHTML}
            </div>
            
            <div class="spelling-result" id="spellingResult"></div>
            
            <div class="spelling-controls">
                <button class="btn" onclick="clearSpelling()"><i class="fas fa-eraser"></i> 清除</button>
                <button class="btn" onclick="checkSpelling()"><i class="fas fa-check"></i> 确定</button>
                <button class="btn" onclick="showSpellingHint()"><i class="fas fa-lightbulb"></i> 提示</button>
                <button class="btn btn-warning" onclick="skipSpelling()"><i class="fas fa-forward"></i> 跳过</button>
            </div>
            
            <div class="spelling-hint" id="spellingHint" style="display:none;">
                <div><strong>单词:</strong> ${word.english}</div>
                <div><strong>中文:</strong> ${word.chinese}</div>
                <div><strong>音标:</strong> ${word.phonetic}</div>
            </div>
        </div>
    `;
}
        // 跳过当前拼写单词
function skipSpelling() {
    const session = systemData.currentSession;
    if (!session) return;
    
    const currentWord = session.words[session.currentIndex];
    const resultElement = document.getElementById('spellingResult');
    
    // 记录为错误
    resultElement.textContent = `已跳过: ${currentWord.english}`;
    resultElement.style.color = 'var(--unknown)';
    session.wrongCount++;
    
    // 记录跳过的单词（新增属性）
    if (!session.skippedWords) {
        session.skippedWords = [];
    }
    session.skippedWords.push({
        word: currentWord,
        reason: 'skipped'
    });
    
    // 延迟后进入下一题
    setTimeout(() => {
        session.currentIndex++;
        startNextQuestion();
    }, 500);
}
        // 添加字母到拼写框
        function addLetterToSpelling(letter) {
            const display = document.getElementById('spellingDisplay');
            display.textContent += letter;
        }
        
        // 清除拼写框
        function clearSpelling() {
            document.getElementById('spellingDisplay').textContent = '';
            document.getElementById('spellingResult').textContent = '';
        }
        
        // 检查拼写
        function checkSpelling() {
            const session = systemData.currentSession;
            if (!session) return;
            
            const currentWord = session.words[session.currentIndex];
            const userInput = document.getElementById('spellingDisplay').textContent;
            const resultElement = document.getElementById('spellingResult');
            
            if (userInput.toLowerCase() === currentWord.english.toLowerCase()) {
                resultElement.textContent = '正确！';
                resultElement.style.color = 'var(--mastered)';
                session.correctCount++;
                 session.wordResults[session.currentIndex] = true;
                // 延迟后进入下一题
                setTimeout(() => {
                    session.currentIndex++;
                    startNextQuestion();
                }, 500);
            } else {
                resultElement.textContent = '错误，请再试一次！';
                resultElement.style.color = 'var(--unknown)';
                session.wrongCount++;
                session.wordResults[session.currentIndex] = false;
            }
        }
        
        // 显示拼写提示
        function showSpellingHint() {
    const hintElement = document.getElementById('spellingHint');
    if (hintElement.style.display === 'none') {
        hintElement.style.display = 'block';
    } else {
        hintElement.style.display = 'none';
    }
}
        
        // 生成错误选项
        function generateWrongOptions(correctWord, type, currentWords, count = 3) {
    const wrongOptions = new Set(); // 使用Set确保选项不重复
    
    // 过滤掉正确答案
    const otherWords = currentWords.filter(word => word.id !== correctWord.id);
    
    // 创建候选词池（包含当前单元和整个词库的单词）
    let candidateWords = [...otherWords];
    if (candidateWords.length < count * 2) { // 确保有足够候选词
        const allWords = systemData.wordLibs.flatMap(lib => 
            (lib.units || []).flatMap(unit => unit.words || [])
        );
        const additionalWords = allWords.filter(word => 
            word.id !== correctWord.id && 
            !otherWords.some(w => w.id === word.id)
        );
        candidateWords = [...candidateWords, ...additionalWords];
    }
    
    // 打乱候选词顺序
    shuffleArray(candidateWords);
    
    // 随机选取错误选项（确保不重复）
    while (wrongOptions.size < count && candidateWords.length > 0) {
        const randomIndex = Math.floor(Math.random() * candidateWords.length);
        const randomWord = candidateWords[randomIndex];
        const optionValue = type === 0 ? randomWord.english : randomWord.chinese;
        
        // 避免选项重复且不与正确答案相同
        if (!wrongOptions.has(optionValue) && optionValue !== (type === 0 ? correctWord.english : correctWord.chinese)) {
            wrongOptions.add(optionValue);
        }
        
        // 移除已选单词避免重复选择
        candidateWords.splice(randomIndex, 1);
    }
    
    return Array.from(wrongOptions);
}

        
        // 检查答案
        function checkAnswer(optionIndex, selectedValue, correctAnswer) {
            const options = document.querySelectorAll('.quiz-option');
            const selectedOption = options[optionIndex];
            
            // 清除之前的状态
            options.forEach(option => {
                option.classList.remove('correct', 'incorrect');
            });
            
            if (selectedValue === correctAnswer) {
                // 回答正确
                selectedOption.classList.add('correct');
                systemData.currentSession.correctCount++;
                 systemData.currentSession.wordResults[systemData.currentSession.currentIndex] = true;
                // 更新生字本计数
        const session = systemData.currentSession;
        const currentWord = session.words[session.currentIndex];
        const studentId = session.studentId;
        
        if (systemData.vocabularyBooks[studentId]) {
            const vocabWord = systemData.vocabularyBooks[studentId].find(w => 
                w.id === currentWord.id
            );
            
            if (vocabWord) {
                // 更新正确计数
                vocabWord.correctCount = (vocabWord.correctCount || 0) + 1;
                
                // 检查是否达到3次正确
                if (vocabWord.correctCount >= 3) {
                    // 从生字本中移除
                    systemData.vocabularyBooks[studentId] = 
                        systemData.vocabularyBooks[studentId].filter(w => w.id !== currentWord.id);
                    alert(`单词 "${currentWord.english}" 已掌握，将从生字本中移除`);
                }
                
                saveSystemData();
            }
        }
            } else {
                // 回答错误
                selectedOption.classList.add('incorrect');
                systemData.currentSession.wrongCount++;
                systemData.currentSession.wordResults[systemData.currentSession.currentIndex] = false;
                // 高亮显示正确答案
                options.forEach(option => {
                    if (option.textContent.trim() === correctAnswer) {
                        option.classList.add('correct');
                    }
                });
            }
            
            // 禁用所有选项
            options.forEach(option => {
                option.style.pointerEvents = 'none';
            });
            
            // 延迟后进入下一题
            setTimeout(() => {
                systemData.currentSession.currentIndex++;
                startNextQuestion();
            }, 500);
        }
    
        
        // 完成复习
        function finishQuiz() {
    if (!systemData.currentSession || systemData.currentSession.type !== 'review') {
        alert('没有正在进行的复习会话');
        return;
    }
    
    const session = systemData.currentSession;
    
    // 创建复习记录
    const student = systemData.students.find(s => s.id === session.studentId);
    
    if (!student) {
        alert('数据错误，无法创建记录');
        return;
    }
    
    const record = {
        id: 'rec' + Date.now(),
        type: 'review',
        reviewType: session.reviewType,
        studentId: session.studentId,
        date: new Date().toISOString(),
        words: session.words.map(word => ({
            id: word.id,
            english: word.english,
            phonetic: word.phonetic,
            chinese: word.chinese
        })),
        totalWords: session.words.length,
        correctCount: session.correctCount,
        wrongCount: session.wrongCount,
        // 新增：保存每个单词的答题结果
        wordResults: session.wordResults ? [...session.wordResults] : []
    };
    
    systemData.learningRecords.push(record);
    saveSystemData();
    
    // 显示复习报告
    showReviewReport(record);
    // 隐藏答题区域，显示报告页面
    document.getElementById('quizSection').style.display = 'none';
}
        
        // 显示复习报告
        // 显示复习报告
function showReviewReport(record) {
    const student = systemData.students.find(s => s.id === record.studentId);
    
    if (!student) {
        alert('数据错误，无法显示报告');
        return;
    }
    
    let reviewTypeText = '';
    switch(record.reviewType) {
        case 'wordToMeaning': reviewTypeText = '看词选义'; break;
        case 'meaningToWord': reviewTypeText = '看义选词'; break;
        case 'soundToWord': reviewTypeText = '听音选词'; break;
        case 'spelling': reviewTypeText = '单词拼写'; break;
    }
    
    let reportHTML = `
        <div class="report-card">
            <div class="report-header">
                <h2>复习报告</h2>
                <p>${student.name} | ${new Date(record.date).toLocaleString()} | ${reviewTypeText}</p>
            </div>
            
            <div class="report-stats">
                <div class="stat-card">
                    <h3>${record.totalWords}</h3>
                    <p>总词汇量</p>
                </div>
                <div class="stat-card">
                    <h3>${record.correctCount}</h3>
                    <p>答对数量</p>
                </div>
                <div class="stat-card">
                    <h3>${record.wrongCount}</h3>
                    <p>答错数量</p>
                </div>
                <div class="stat-card">
                    <h3>${Math.round((record.correctCount / record.totalWords) * 100)}%</h3>
                    <p>正确率</p>
                </div>
            </div>
            
            <h3>词汇列表</h3>
            <div class="word-list">
    `;
    
    // 修复：直接从记录中获取答题结果，而不是依赖当前会话
    const wordResults = record.wordResults || [];
    
    record.words.forEach((word, index) => {
        // 修复：使用记录中保存的答题结果
        const isCorrect = wordResults[index] || false;
        
        reportHTML += `
            <div class="word-item">
                <div onclick="speakWord('${word.english}')">
                    <strong>${word.english}</strong>
                    <div>${word.phonetic} | ${word.chinese}</div>
                </div>
                <div>
                    <span class="${isCorrect ? 'status-mastered' : 'status-unknown'}" 
                          style="padding: 3px 8px; border-radius: 10px; font-size: 0.9rem;">
                        ${isCorrect ? '答对' : '答错'}
                    </span>
                </div>
            </div>
        `;
    });
    
    reportHTML += `
            </div>
        </div>
    `;
    
    document.getElementById('reportContent').innerHTML = reportHTML;
    
    // 设置返回按钮
    document.getElementById('reportBackBtn').onclick = function() {
        showPage('reviewPage');
        // 重置复习会话
        systemData.currentSession = null;
    };
    
    showPage('reportPage');
}
        
        // 渲染生字本
        function renderVocabularyBooks() {
            const container = document.getElementById('vocabBooks');
            container.innerHTML = '';
            
            systemData.students.forEach(student => {
                const vocabBook = systemData.vocabularyBooks[student.id] || [];
                
                const bookCard = document.createElement('div');
                bookCard.className = 'record-card';
                bookCard.innerHTML = `
                    <div class="record-header">
                        <div class="record-title">${student.name} 的生字本</div>
                        <div class="record-meta">
                            <span>生词数量: ${vocabBook.length}</span>
                        </div>
                    </div>
                    
                    <button class="btn" onclick="viewVocabularyBook('${student.id}')"><i class="fas fa-eye"></i> 查看生字本</button>
                `;
                
                container.appendChild(bookCard);
            });
        }
        
        // 查看生字本
        function viewVocabularyBook(studentId) {
            const student = systemData.students.find(s => s.id === studentId);
            const vocabBook = systemData.vocabularyBooks[studentId] || [];
            
            if (!student) return;
            
            let reportHTML = `
                <div class="report-card">
                    <div class="report-header">
                        <h2>${student.name} 的生字本</h2>
                        <p>${vocabBook.length}个生词</p>
                    </div>
                    
                    <div class="word-list">
            `;
            
            vocabBook.forEach(word => {
                reportHTML += `
                    <div class="word-item">
                        <div onclick="speakWord('${word.english}')">
                            <strong>${word.english}</strong>
                            <div>${word.phonetic} | ${word.chinese}</div>
                        </div>
                        <div>
                            <span>已掌握次数: ${word.correctCount || 0}/3</span>
                        </div>
                    </div>
                `;
            });
            
            reportHTML += `
                    </div>
                </div>
            `;
            
            document.getElementById('reportContent').innerHTML = reportHTML;
            
            // 设置返回按钮
            document.getElementById('reportBackBtn').onclick = function() {
                showPage('vocabularyBookPage');
            };
            
            showPage('reportPage');
        }
        
        // 渲染学习记录
        function renderRecords() {
    const container = document.getElementById('recordList');
    container.innerHTML = '';
    
    const studentId = document.getElementById('recordStudent').value;
    const recordType = document.getElementById('recordType').value;
    const startDate = document.getElementById('startDate').value;
    const endDate = document.getElementById('endDate').value;
    
    const filteredRecords = systemData.learningRecords.filter(record => {
        // 学员筛选
        if (studentId && record.studentId !== studentId) return false;
        
        // 类型筛选
        if (recordType && record.type !== recordType) return false;
        
        // 日期筛选
        const recordDate = new Date(record.date).toISOString().split('T')[0];
        if (startDate && recordDate < startDate) return false;
        if (endDate && recordDate > endDate) return false;
        
        return true;
    });
    
    if (filteredRecords.length === 0) {
        container.innerHTML = '<div style="text-align:center; padding:20px; color:#666;">没有找到匹配的学习记录</div>';
        return;
    }
    
    // 按日期降序排序
    filteredRecords.sort((a, b) => new Date(b.date) - new Date(a.date));
    
    filteredRecords.forEach(record => {
        try {
            const student = systemData.students.find(s => s.id === record.studentId);
            if (!student) return;
            
            const recordCard = document.createElement('div');
            recordCard.className = 'record-card';
            
            // 格式化日期
            const dateObj = new Date(record.date);
            const formattedDate = `${dateObj.getFullYear()}/${(dateObj.getMonth()+1).toString().padStart(2, '0')}/${dateObj.getDate().toString().padStart(2, '0')} ${dateObj.getHours().toString().padStart(2, '0')}:${dateObj.getMinutes().toString().padStart(2, '0')}`;
            
            // 设置记录类型和状态
            let recordTypeText = '';
            let statusBadge = '';
            let statsInfo = '';
            
            if (record.type === 'learning') {
                recordTypeText = '单词学习';
                statusBadge = `<span class="status-badge learning-badge">学习</span>`;
                statsInfo = `学习词汇: ${record.learnedWords || 0}/${record.totalWords || 0} | 认识: ${record.knownCount || 0} | 不认识: ${record.unknownCount || 0}`;
            } else {
                recordTypeText = '抗遗忘复习';
                statusBadge = `<span class="status-badge review-badge">复习</span>`;
                
                let typeText = '';
                switch(record.reviewType) {
                    case 'wordToMeaning': typeText = '看词选义'; break;
                    case 'meaningToWord': typeText = '看义选词'; break;
                    case 'soundToWord': typeText = '听音选词'; break;
                    case 'spelling': typeText = '单词拼写'; break;
                    default: typeText = '未知类型';
                }
                
                statsInfo = `${typeText} | 正确: ${record.correctCount || 0} | 错误: ${record.wrongCount || 0} | 正确率: ${record.totalWords ? Math.round((record.correctCount / record.totalWords) * 100) : 0}%`;
            }
            
            recordCard.innerHTML = `
                <div class="record-header">
                    <div>
                        <div class="record-title">
                            ${student.name} 的学习记录 
                            ${statusBadge}
                        </div>
                        <div class="record-meta">
                            <span><i class="fas fa-clock"></i> ${formattedDate}</span>
                        </div>
                    </div>
                    <div class="record-meta">
                        <span>${statsInfo}</span>
                    </div>
                </div>
                <div class="record-actions">
                    <button class="btn" onclick="viewRecord('${record.id}')">
                        <i class="fas fa-file-alt"></i> 查看详情
                    </button>
                    <button class="btn" onclick="exportRecordToPDF('${record.id}')">
                        <i class="fas fa-file-export"></i> 导出PDF
                    </button>
                    <button class="btn btn-danger" onclick="deleteRecord('${record.id}')">
                        <i class="fas fa-trash"></i> 删除
                    </button>
                </div>
            `;
            
            container.appendChild(recordCard);
        } catch (e) {
            console.error('渲染记录时出错:', e);
            // 跳过错误记录，继续渲染其他
        }
    });
}     
        // 筛选记录
        function filterRecords() {
            renderRecords();
        }
        
        // 查看记录详情
        function viewRecord(recordId) {
            const record = systemData.learningRecords.find(r => r.id === recordId);
            if (!record) return;
            
            if (record.type === 'learning') {
                showLearningReport(record);
            } else {
                showReviewReport(record);
            }
        }
        
        // 删除记录
        function deleteRecord(recordId) {
            if (!confirm('确定要删除这条记录吗？此操作不可恢复。')) return;
            
            systemData.learningRecords = systemData.learningRecords.filter(r => r.id !== recordId);
            saveSystemData();
            renderRecords();
        }

        
      // 发音设置
const pronunciationSettings = {
    method: localStorage.getItem('pronunciationMethod') || 'webSpeech',
    japaneseEnabled: localStorage.getItem('japanesePronunciation') === 'true' || false
};

// 切换日语发音模式
function toggleJapanesePronunciation() {
    pronunciationSettings.japaneseEnabled = !pronunciationSettings.japaneseEnabled;
    localStorage.setItem('japanesePronunciation', pronunciationSettings.japaneseEnabled);
    
    // 更新所有按钮状态
    updateJapanesePronunciationButtons();
    
    // 显示状态提示
    const status = pronunciationSettings.japaneseEnabled ? '已启用' : '已禁用';
    const color = pronunciationSettings.japaneseEnabled ? '#28a745' : '#dc3545';
    
    // 创建状态提示
    const message = document.createElement('div');
    message.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${color};
        color: white;
        padding: 15px 20px;
        border-radius: 10px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        z-index: 1000;
        animation: slideIn 0.3s ease;
    `;
    message.innerHTML = `
        <i class="fas ${pronunciationSettings.japaneseEnabled ? 'fa-check-circle' : 'fa-times-circle'}"></i>
        <strong>${status}日语发音</strong>
        <div style="font-size: 0.8rem; margin-top: 5px;">
            点击单词将发音为${pronunciationSettings.japaneseEnabled ? '日语' : '英语'}
        </div>
    `;
    
    document.body.appendChild(message);
    
    // 3秒后移除提示
    setTimeout(() => {
        message.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => document.body.removeChild(message), 300);
    }, 3000);
    
    // 添加动画样式
    if (!document.getElementById('animationStyles')) {
        const style = document.createElement('style');
        style.id = 'animationStyles';
        style.textContent = `
            @keyframes slideIn {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
            @keyframes slideOut {
                from { transform: translateX(0); opacity: 1; }
                to { transform: translateX(100%); opacity: 0; }
            }
        `;
        document.head.appendChild(style);
    }
}

// 更新所有日语发音按钮状态
function updateJapanesePronunciationButtons() {
    const buttons = document.querySelectorAll('.jp-pronunciation-switch');
    const statusTexts = document.querySelectorAll('#jpPronunciationStatus, #reviewJpPronunciationStatus');
    
    buttons.forEach(btn => {
        if (pronunciationSettings.japaneseEnabled) {
            btn.classList.add('active');
            btn.innerHTML = '<i class="fas fa-language"></i> <span>日语发音已启用</span>';
        } else {
            btn.classList.remove('active');
            btn.innerHTML = '<i class="fas fa-language"></i> <span>启用日语发音</span>';
        }
    });
    
    statusTexts.forEach(span => {
        if (span) {
            span.textContent = pronunciationSettings.japaneseEnabled ? '日语发音已启用' : '启用日语发音';
        }
    });
    
    // 重新渲染当前页面以更新提示文本
    if (document.getElementById('wordStudySection').style.display === 'block') {
        const session = systemData.currentSession;
        if (session && session.words) {
            renderWordCards(session.words, session.studentId);
        }
    }
}

// 统一的单词发音函数（根据设置决定发英语还是日语）
function speakCurrentWord(word) {
    if (pronunciationSettings.japaneseEnabled) {
        speakJapanese(word);
    } else {
        // 使用当前的英语发音设置
        if (pronunciationSettings.method === 'youdao') {
            youdaoSpeak(word);
        } else {
            webSpeechSpeak(word);
        }
    }
}

// 日语发音功能
function speakJapanese(text) {
    if (!text || text.trim() === '') {
        return;
    }
    
    console.log('日语发音:', text);
    
    // 方法1: 使用Web Speech API（如果支持日语）
    if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = 'ja-JP'; // 日语
        utterance.rate = 0.9; // 稍慢一点
        utterance.volume = 1.0;
        
        // 获取可用的语音
        const voices = speechSynthesis.getVoices();
        const japaneseVoice = voices.find(voice => 
            voice.lang.includes('ja') || voice.lang.includes('jp') || 
            voice.name.toLowerCase().includes('japanese')
        );
        
        if (japaneseVoice) {
            utterance.voice = japaneseVoice;
            speechSynthesis.speak(utterance);
            return;
        }
    }
    
    // 方法2: 使用Google翻译TTS（备用方案）
    speakJapaneseWithGoogleTTS(text);
}

// 使用Google翻译TTS进行日语发音
function speakJapaneseWithGoogleTTS(text) {
    try {
        // 清除文本中的特殊字符
        const cleanText = text.replace(/[^\w\s]/gi, '');
        
        // 创建音频元素
        const audio = new Audio();
        audio.src = `https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=ja&q=${encodeURIComponent(cleanText)}`;
        audio.volume = 1.0;
        
        audio.onerror = function() {
            console.error('日语TTS加载失败');
            // 降级到英语发音
            alert('日语发音失败，将使用英语发音');
            speakCurrentWord(text); // 这会回退到英语
        };
        
        audio.play();
    } catch (error) {
        console.error('日语发音出错:', error);
        // 降级到英语发音
        if (pronunciationSettings.method === 'youdao') {
            youdaoSpeak(text);
        } else {
            webSpeechSpeak(text);
        }
    }
}

// Web Speech API发音
function webSpeechSpeak(word) {
    if ('speechSynthesis' in window) {
        speechSynthesis.cancel();
        
        const utterance = new SpeechSynthesisUtterance(word);
        utterance.lang = 'en-US';
        utterance.rate = 1.0;
        
        const voices = speechSynthesis.getVoices();
        const englishVoice = voices.find(voice => 
            voice.lang.includes('en') && voice.name.includes('Google')
        );
        
        if (englishVoice) {
            utterance.voice = englishVoice;
        }
        
        speechSynthesis.speak(utterance);
    } else {
        alert('您的浏览器不支持语音合成功能，将使用有道发音');
        youdaoSpeak(word);
    }
}

// 有道发音
function youdaoSpeak(word) {
    const audio = new Audio(`https://dict.youdao.com/dictvoice?audio=${encodeURIComponent(word)}&type=2`);
    audio.play().catch(e => {
        console.error('有道发音失败:', e);
        // 降级到Web Speech API
        webSpeechSpeak(word);
    });
}

// 初始化发音设置
function initPronunciationSettings() {
    const savedMethod = localStorage.getItem('pronunciationMethod');
    if (savedMethod) {
        setPronunciationMethod(savedMethod);
    }
    
    // 初始化日语发音状态
    const japaneseEnabled = localStorage.getItem('japanesePronunciation') === 'true';
    pronunciationSettings.japaneseEnabled = japaneseEnabled;
    
    // 更新按钮状态
    setTimeout(updateJapanesePronunciationButtons, 100);
}
// 初始化语音合成
function initSpeechSynthesis() {
    if ('speechSynthesis' in window) {
        // 预加载语音列表
        speechSynthesis.getVoices();
        
        // 监听语音列表变化
        speechSynthesis.onvoiceschanged = function() {
            console.log('语音列表已加载');
        };
    }
}

        // 打乱数组顺序
        function shuffleArray(array) {
            const result = [...array];
            for (let i = result.length - 1; i > 0; i--) {
                const j = Math.floor(Math.random() * (i + 1));
                [result[i], result[j]] = [result[j], result[i]];
            }
            return result;
        }
        
        // 日期格式化辅助函数
        function formatDate(dateStr) {
            const date = new Date(dateStr);
            return `${date.getFullYear()}/${date.getMonth() + 1}/${date.getDate()}`;
        }
        
        // 导出PDF报告
        function exportToPDF() {
             const element = document.getElementById('reportContent');
    if (!element || element.innerHTML.trim() === '') {
        alert('没有可导出的报告内容');
        return;
    }
    
    // 添加生成中的提示
    const loading = document.createElement('div');
    loading.style = 'position:fixed; top:0; left:0; width:100%; height:100%; background:rgba(0,0,0,0.5); color:white; display:flex; justify-content:center; align-items:center; z-index:2000;';
    loading.innerHTML = '<div style="font-size:24px;">正在生成PDF，请稍候...</div>';
    document.body.appendChild(loading);
    
    // 设置PDF生成选项
    const options = {
        scale: 2, // 提高清晰度
        useCORS: true, // 允许跨域图片
        logging: false // 禁用日志
    };
    
    // 使用html2canvas生成图片
    html2canvas(element, options).then(canvas => {
        const imgData = canvas.toDataURL('image/png');
        const pdf = new jspdf.jsPDF('p', 'mm', 'a4');
        
        const imgWidth = 210; // A4宽度
        const pageHeight = 297; // A4高度
        const imgHeight = canvas.height * imgWidth / canvas.width;
        let heightLeft = imgHeight;
        let position = 0;
        
        // 添加第一页
        pdf.addImage(imgData, 'PNG', 0, position, imgWidth, imgHeight);
        heightLeft -= pageHeight;
        
        // 添加额外页
        while (heightLeft >= 0) {
            position = heightLeft - imgHeight;
            pdf.addPage();
            pdf.addImage(imgData, 'PNG', 0, position, imgWidth, imgHeight);
            heightLeft -= pageHeight;
        }
        
        // 保存并移除加载提示
        pdf.save('学习报告.pdf');
        document.body.removeChild(loading);
    }).catch(error => {
        console.error('导出PDF失败:', error);
        alert('导出PDF失败，请重试');
        document.body.removeChild(loading);
    });
}
        
        // 导出单个记录为PDF
        function exportRecordToPDF(recordId) {
            const record = systemData.learningRecords.find(r => r.id === recordId);
            if (!record) return;
            
            if (record.type === 'learning') {
                showLearningReport(record);
                setTimeout(() => {
                    exportToPDF();
                    showPage('recordPage');
                }, 500);
            } else {
                showReviewReport(record);
                setTimeout(() => {
                    exportToPDF();
                    showPage('recordPage');
                }, 500);
            }
        }
        
        // 刷新学习页面
        function refreshLearningPage() {
            document.getElementById('progressSection').style.display = 'none';
            document.getElementById('wordStudySection').style.display = 'none';
            document.getElementById('wordGrid').innerHTML = '';
        }
        
        // 刷新复习页面
        function refreshReviewPage() {
            document.getElementById('quizSection').style.display = 'none';
            document.getElementById('quizArea').innerHTML = '';
        }
        
        // 初始化页面
        document.addEventListener('DOMContentLoaded', function() {
            // 设置默认显示登录页
            document.getElementById('loginPage').style.display = 'flex';
        });
    </script>
</body>
</html>
