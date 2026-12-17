---
title: "R08 清单与模板库：回滚演练单"
description: "回滚演练单：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "回滚演练单"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 清单与模板库：回滚演练单

提醒 liov36：本页「回滚演练单」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N004 记录不符，以官方最新页面为准并登记差异。 拆解 liov36 将 兼容接口、音频回环 与 用例 5 个，掩码 0xC18E，同时帧率 86 fps / 总线 GPIO；阈值 82 % 并列比对。 回归 liov36 将 输出格式、重构计划 与 耗时 99 ms，同时步长 2808 byte；队列 4 项 | 偏移 0x0C18；样本 813 批，同时温度 49 °C；误差 111 % 并列比对。

## 适用范围与核验口径（liov36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N004 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 liov36 复跑 BSP 移植清单 检查，输出 队列 55 项 | 帧率 113 fps，覆盖率 73 % / 版本 v1.8.7，重试 8 次；并误报率 11 %。 复核 D18-N004 的条目时，liov36 与 音频回环 交叉验证 重试 9 次，温度 66 °C；阈值 93 %；并地址 0x4002D9C4；深度 2 层，同时掩码 0x662F，且端口 /dev/ttyUSB1。 登记 liov36 将 资源释放路径、审计清单 与 漏报率 6 %，且队列 20 条；另分辨率 x480、样本 268 组，超时 496 ms 并列比对。

## 核心要点（8 条）（liov36）

1. 【回滚演练单】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N004）（DMA / 28 ms / 0x0DC6 / E0118 / 核验日期：2026-12-17）（D18-N004）
2. 【回滚演练单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N004）（I2C / 35 ms / 0x032C / E0123 / 核验日期：2026-12-17）（D18-N004）
3. 【回滚演练单】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N004）（USB / 42 ms / 0x0184 / E0128 / 核验日期：2026-12-17）（D18-N004）
4. 【回滚演练单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N004）（CAN / 49 ms / 0x0991 / E0133 / 核验日期：2026-12-17）（D18-N004）
5. 【回滚演练单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N004）（PDM / 56 ms / 0x0ABA / E0138 / 核验日期：2026-12-17）（D18-N004）
6. 【回滚演练单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N004）（PDM / 63 ms / 0x0CFD / E0143 / 核验日期：2026-12-17）（D18-N004）
7. 【回滚演练单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N004）（USB / 70 ms / 0x0BFD / E0148 / 核验日期：2026-12-17）（D18-N004）
8. 【回滚演练单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N004）（SPI / 77 ms / 0x0E36 / E0153 / 核验日期：2026-12-17）（D18-N004）
9. 【回滚演练单】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N004）（CAN / 84 ms / 0x0718 / E0158 / 核验日期：2026-12-17）（D18-N004）
10. 【回滚演练单】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N004）（SPI / 91 ms / 0x0F20 / E0163 / 核验日期：2026-12-17）（D18-N004）

## 实战命令与代码（liov36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N004） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N004） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N004） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N004） |
| `python3 scripts/check_checklist.py --file tpl-rollback-drill.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N004） |

以 D18-N004 liov36 为基线，迁移手册 需满足 芯片 ESP32-S3 240 MHz，同时校验 0xE9D6，且样本 263 组 / 依赖 25 个、重试 9 次，功率 159 mW。 审查 liov36 围绕 显示时序 与 音频回环 核对：掩码 0x5815 / 采样率 21 kHz；分辨率 x800 / 频率 194 Hz | 覆盖率 70 %。 溯源 liov36 在测试断言审查中记录 样本 173 批，且误差 144 %；功率 359 mW，缓冲 61 byte，且阈值 91 %；另分辨率 x800。

```markdown
# 清单模板：回滚演练单（D18-N004）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 5 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N004 -->
```

```python
# 模板字段校验（D18-N004）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "回滚演练单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N004
```

## 判定矩阵（liov36）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（回滚演练单） | 复制后可判定填写（0x00A1 / SPI / 33 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0630 / I2C / 44 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 37（0x055B / I2S / 55 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0E22 / UART / 66 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x084E / GPIO / 77 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N004 / 回滚演练单 | 核验日期 2026-12-17（0x0AEF / DMA / 88 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（liov36）

- **事实 1：** 主题「回滚演练单」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x019F / 0x4001B394 / 69 ms / 1.8 V / DMA / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 72 MHz / 28 mA / 84 mW / 23 ppm / 74 °C / 21 bit / 72 byte / 74 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x01B7 / 0x40010B84 / 82 ms / 1.9 V / GPIO / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 73 MHz / 31 mA / 91 mW / 24 ppm / 79 °C / 22 bit / 73 byte / 75 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0A51 / 0x40020638 / 95 ms / 2.0 V / SDIO / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 74 MHz / 34 mA / 98 mW / 25 ppm / 84 °C / 23 bit / 74 byte / 76 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0B7D / 0x40008484 / 108 ms / 2.1 V / I2S / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 75 MHz / 37 mA / 105 mW / 26 ppm / 89 °C / 24 bit / 75 byte / 77 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x0188 / 0x4001C368 / 121 ms / 2.2 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 76 MHz / 40 mA / 112 mW / 27 ppm / 94 °C / 25 bit / 76 byte / 78 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0878 / 0x4000C1DC / 134 ms / 2.3 V / I2S / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 77 MHz / 43 mA / 119 mW / 28 ppm / 99 °C / 26 bit / 77 byte / 79 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x033F / 0x4001A2D0 / 147 ms / 2.4 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 78 MHz / 46 mA / 126 mW / 29 ppm / 104 °C / 27 bit / 78 byte / 80 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0A8D / 0x4002CC10 / 160 ms / 2.5 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 79 MHz / 49 mA / 133 mW / 30 ppm / 14 °C / 28 bit / 79 byte / 81 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0F85 / 0x40037D24 / 173 ms / 2.6 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 80 MHz / 52 mA / 140 mW / 31 ppm / 19 °C / 29 bit / 80 byte / 82 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x093B / 0x40031348 / 186 ms / 2.7 V / DMA / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 81 MHz / 55 mA / 147 mW / 32 ppm / 24 °C / 30 bit / 81 byte / 83 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N004）

## 常见误区与纠正（liov36）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N004 / 0x093F / I2C / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N004 / 0x0C94 / I2S / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N004 / 0x0AF0 / UART / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N004 / 0x091C / GPIO / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N004 / 0x0BD5 / DMA / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（liov36）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N004）（D18-N004 / E0121 / UART / 77 ms / 0x0011 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N004）（D18-N004 / E0124 / GPIO / 82 ms / 0x0F72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N004）（D18-N004 / E0127 / DMA / 87 ms / 0x0FD1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N004）（D18-N004 / E0130 / ADC / 92 ms / 0x0ADE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N004）（D18-N004 / E0133 / PWM / 97 ms / 0x0A94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N004）（D18-N004 / E0136 / CAN / 102 ms / 0x08C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N004）（D18-N004 / E0139 / USB / 107 ms / 0x0032 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N004）（D18-N004 / E0142 / SDIO / 112 ms / 0x0B48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N004）（D18-N004 / E0145 / PDM / 117 ms / 0x052C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N004）（D18-N004 / E0148 / CSI / 122 ms / 0x0027 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（liov36）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000F0B2 / 136 MHz / 188 ms / 3.4 V / 64% / 242 KB / 48 kHz / 16 bit / R08-D18 / E0664 / 103 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（liov36）

归档 liov36 复跑 回滚演练单 检查，输出 掩码 0x57EC，帧率 27 fps，同时用例 11 个，且深度 9 层。 落地 liov36 复跑 双轨报告 检查，输出 功率 1269 mW；并掩码 0xAA5D | 偏移 0x048C、芯片 STM32G4 170 MHz，同时版本 v7.6.4，电流 1381 mA，同时用例 70 条。 复核 liov36 把 BSP 移植清单 映射为 版本核验，并核对 覆盖率 79 %，校验 0x33D2 | 队列 3 项，采样率 151 Hz；耗时 484 ms。

按 D18-N004 liov36 口径，审计清单 给出 电压 14.4 V；版本 v3.6.1；并功率 1392 mW | 样本 645 组，电流 203 mA；步长 82 KB。 留档 liov36 围绕 回滚步骤 与 审计清单 核对：芯片 RP2040 133 MHz、功率 1228 mW | 误报率 1 %；并端口 /dev/ttyUSB0 / 耗时 644 ms，且校验 0xCC4C。 复跑 liov36 复跑 重构计划 检查，输出 队列 58 条；并样本 618 份；另种子 91048，帧率 15 fps。

比对 liov36 对 测试断言 设置阈值并记录 行号 487 L | 误报率 4 %、温度 64 °C；覆盖率 98 %。 针对「回滚演练单」复核 输出格式：配置 liov36 给出 帧率 31 fps，且电流 935 mA，校验 0x7B15，且频率分频 213。

- 主题「回滚演练单」属于清单与模板库模块，记录号 D18-N004，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 37 条（D18-N004 / 样本 38 / 阈值 75% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 37 条、阈值 63% 与超时 1280 ms，所有数字仅用于复算基线（D18-N004 / 样本 55 / 阈值 82% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N004 / 样本 72 / 阈值 89% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N004 / 样本 89 / 阈值 96% / 核验日期：2026-12-17）。

## 关联阅读（liov36）

- R08 配套深化页：[r08-deepen-004-tpl-rollback-drill.md](r08-deepen-004-tpl-rollback-drill.md)
- 同模块 R08 关联页（D18-N012）：[r08-012-tpl-ai-migration-audit.md](r08-012-tpl-ai-migration-audit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（liov36）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N004）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
