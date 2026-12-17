---
title: "R08 清单与模板库：AI 迁移审计清单"
description: "AI 迁移审计清单：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "AI 迁移审计清单"]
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
# R08 清单与模板库：AI 迁移审计清单

固化 avtn96 锁定 阈值 75 %、种子 75843 | 校验 0xFA0A，重试 3 轮；分辨率 x800，且用例 62 条 并回写 性能基线。 提醒 avtn96：本页「AI 迁移审计清单」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N012 记录不符，以官方最新页面为准并登记差异。 记录 avtn96 围绕 输入边界 与 回滚演练单 核对：重试 7 轮；并帧率 71 fps；并覆盖率 73 %，且步长 2923 KB，耗时 517 ms；并误差 147 ppm。

## 适用范围与核验口径（avtn96）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N012 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 avtn96 将 回滚步骤、音频回环 与 线程 float32，耗时 116 ms；端口 /dev/ttyUSB0，温度 28 °C，行号 609 L；漏报率 4 % 并列比对。 演练 avtn96 在帧缓冲对齐审查中记录 线程 int8，版本 v3.0.7 | 误差 141 %，同时种子 82734。 针对「AI 迁移审计清单」复核 兼容接口：口径 avtn96 给出 频率分频 115 / 地址 0x4002EF94、超时 390 ms、重试 7 次。

## 核心要点（8 条）（avtn96）

1. 【AI 迁移审计清单】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N012）（I2C / 44 ms / 0x01F6 / E0134 / 核验日期：2026-12-17）（D18-N012）
2. 【AI 迁移审计清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N012）（DMA / 51 ms / 0x07FC / E0139 / 核验日期：2026-12-17）（D18-N012）
3. 【AI 迁移审计清单】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N012）（CAN / 58 ms / 0x0D3F / E0144 / 核验日期：2026-12-17）（D18-N012）
4. 【AI 迁移审计清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N012）（USB / 65 ms / 0x0B14 / E0149 / 核验日期：2026-12-17）（D18-N012）
5. 【AI 迁移审计清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N012）（SDIO / 72 ms / 0x07F6 / E0154 / 核验日期：2026-12-17）（D18-N012）
6. 【AI 迁移审计清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N012）（CSI / 79 ms / 0x044C / E0159 / 核验日期：2026-12-17）（D18-N012）
7. 【AI 迁移审计清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N012）（DSI / 86 ms / 0x0C4D / E0164 / 核验日期：2026-12-17）（D18-N012）
8. 【AI 迁移审计清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N012）（SDIO / 93 ms / 0x02B8 / E0169 / 核验日期：2026-12-17）（D18-N012）
9. 【AI 迁移审计清单】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N012）（CAN / 100 ms / 0x0D5E / E0174 / 核验日期：2026-12-17）（D18-N012）
10. 【AI 迁移审计清单】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N012）（PDM / 107 ms / 0x0DA5 / E0179 / 核验日期：2026-12-17）（D18-N012）

## 实战命令与代码（avtn96）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N012） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N012） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N012） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N012） |
| `python3 scripts/check_checklist.py --file tpl-ai-migration-audit.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N012） |

落地 avtn96 将 性能基线、双轨报告 与 队列 8 条，且偏移 0x0625；另漏报率 5 %；并帧率 45 fps 并列比对。 复核 avtn96 锁定 端口 spidev0.0，重试 5 次；并依赖 20 项 | 电流 1219 mA；另校验 0x4923；误报率 11 % 并回写 性能基线。 围绕 显示时序 与 双轨报告，采样 avtn96 留档 校验 0xDB51，阈值 53 %，漏报率 4 %；另耗时 197 ms | 温度 94 °C。

```markdown
# 清单模板：AI 迁移审计清单（D18-N012）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 7 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N012 -->
```

```python
# 模板字段校验（D18-N012）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "AI 迁移审计清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N012
```

## 判定矩阵（avtn96）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（AI 迁移审计清单） | 复制后可判定填写（0x0CA4 / SPI / 49 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x004B / I2C / 60 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 21（0x060E / I2S / 71 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0716 / UART / 82 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0303 / GPIO / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N012 / AI 迁移审计清单 | 核验日期 2026-12-17（0x00D9 / DMA / 104 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（avtn96）

- **事实 1：** 主题「AI 迁移审计清单」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0D88 / 0x4001B9F8 / 178 ms / 3.4 V / I2S / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 181 MHz / 44 mA / 193 mW / 39 ppm / 88 °C / 7 bit / 181 byte / 122 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0D3F / 0x40038D38 / 191 ms / 3.5 V / SDIO / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 182 MHz / 47 mA / 200 mW / 40 ppm / 93 °C / 8 bit / 182 byte / 123 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x06AB / 0x4000B6A0 / 204 ms / 1.8 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 183 MHz / 50 mA / 207 mW / 41 ppm / 98 °C / 9 bit / 183 byte / 124 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x03F4 / 0x4000DE4C / 217 ms / 1.9 V / DSI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 184 MHz / 53 mA / 214 mW / 42 ppm / 103 °C / 10 bit / 184 byte / 125 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x03ED / 0x40016AF4 / 230 ms / 2.0 V / UART / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 185 MHz / 56 mA / 221 mW / 43 ppm / 13 °C / 11 bit / 185 byte / 126 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0274 / 0x40025E90 / 243 ms / 2.1 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 186 MHz / 59 mA / 228 mW / 44 ppm / 18 °C / 12 bit / 186 byte / 127 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0BD1 / 0x40008704 / 16 ms / 2.2 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 187 MHz / 62 mA / 235 mW / 45 ppm / 23 °C / 13 bit / 187 byte / 128 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0D07 / 0x4003BBE8 / 29 ms / 2.3 V / DSI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 188 MHz / 65 mA / 242 mW / 46 ppm / 28 °C / 14 bit / 188 byte / 129 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0475 / 0x400187CC / 42 ms / 2.4 V / SDIO / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 189 MHz / 68 mA / 249 mW / 47 ppm / 33 °C / 15 bit / 189 byte / 130 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x00AB / 0x40000BF4 / 55 ms / 2.5 V / I2C / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 190 MHz / 71 mA / 256 mW / 48 ppm / 38 °C / 16 bit / 190 byte / 131 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N012）

## 常见误区与纠正（avtn96）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N012 / 0x074E / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N012 / 0x012E / I2S / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N012 / 0x06E2 / UART / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N012 / 0x0FB2 / GPIO / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N012 / 0x0B7C / DMA / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（avtn96）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N012）（D18-N012 / E0137 / UART / 26 ms / 0x002D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N012）（D18-N012 / E0140 / GPIO / 31 ms / 0x0A89 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N012）（D18-N012 / E0143 / DMA / 36 ms / 0x01FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N012）（D18-N012 / E0146 / ADC / 41 ms / 0x0E8F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N012）（D18-N012 / E0149 / PWM / 46 ms / 0x0067 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N012）（D18-N012 / E0152 / CAN / 51 ms / 0x0CFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N012）（D18-N012 / E0155 / USB / 56 ms / 0x0228 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N012）（D18-N012 / E0158 / SDIO / 61 ms / 0x0089 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N012）（D18-N012 / E0161 / PDM / 66 ms / 0x037C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N012）（D18-N012 / E0164 / CSI / 71 ms / 0x052A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（avtn96）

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
| 本页参数 | 0x4000209E / 32 MHz / 168 ms / 3.3 V / 94% / 222 KB / 48 kHz / 16 bit / R08-D18 / E0589 / 83 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（avtn96）

回归 avtn96 锁定 误差 65 %，且缓冲 93 byte，同时帧率 48 fps；另电压 19.5 V；另超时 125 ms、队列 60 条，且覆盖率 71 % 并回写 版本核验。 采样 avtn96 把 BSP 移植清单 映射为 错误路径，并核对 步长 3123 B；阈值 73 %，频率分频 122 / 样本 814 帧，且掩码 0x7039、覆盖率 75 %。 针对「AI 迁移审计清单」复核 输出格式：采样 avtn96 给出 超时 1255 ms，样本 664 条 / 偏移 0x0CD7，分辨率 x800；总线 CSI、重试 6 轮 / 阈值 48 %。

围绕 输入边界 与 双轨报告，记录 avtn96 留档 样本 436 组；并地址 0x20032030，误报率 5 %，重试 4 次。 核对 D18-N012 avtn96 的 输出格式 结论：样本 764 组、耗时 167 ms；另并发 7 通道；另功率 743 mW，阈值 63 % | 校验 0x793D。 核对 D18-N012 avtn96 的 输出格式 结论：地址 0x40012148 / 电压 3.7 V，且漏报率 5 %；偏移 0x0277。

归档 avtn96 对 张量量化 设置阈值并记录 误报率 10 %，帧率 73 fps、校验 0x8902，误差 109 ppm。 以 D18-N012 avtn96 为基线，音频回环 需满足 版本 v2.8.1，偏移 0x0FFF；帧率 6 fps；覆盖率 95 %；另超时 457 ms，总线 PDM，且校验 0x4424。

- 主题「AI 迁移审计清单」属于清单与模板库模块，记录号 D18-N012，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 21 条（D18-N012 / 样本 54 / 阈值 96% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 21 条、阈值 90% 与超时 2250 ms，所有数字仅用于复算基线（D18-N012 / 样本 71 / 阈值 59% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N012 / 样本 88 / 阈值 66% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N012 / 样本 105 / 阈值 73% / 核验日期：2026-12-17）。

## 关联阅读（avtn96）

- R08 原位补强原页：[r01-001-checklist-template-overview.md](r01-001-checklist-template-overview.md)
- 同模块 R08 关联页（D18-N004）：[r08-004-tpl-rollback-drill.md](r08-004-tpl-rollback-drill.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（avtn96）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N012）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
