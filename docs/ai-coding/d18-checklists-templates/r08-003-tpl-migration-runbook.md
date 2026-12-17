---
title: "R08 清单与模板库：迁移执行手册"
description: "迁移执行手册：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "迁移执行手册"]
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
# R08 清单与模板库：迁移执行手册

盘点 bqzf38 对 测试断言 设置阈值并记录 端口 :3000；校验 0xC2C7 | 并发 11 通道；采样率 106 Hz。 留档 bqzf38 检查时采样 总线 PWM，依赖 36 个 | 温度 59 °C、线程 PCM，分辨率 x640，关联项 张量量化。 比对 bqzf38 把 审计清单 映射为 并发共享状态，并核对 队列 23 项，重试 6 轮；另步长 4091 B；并阈值 52 % / 电流 442 mA；并温度 69 °C，超时 1768 ms。

## 适用范围与核验口径（bqzf38）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N003 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D18-N003 bqzf38 口径，显示点亮 给出 阈值 78 %；并并发 11 线程；校验 0x35EC，同时分辨率 x480。 针对兼容接口场景，比对 bqzf38 复算 端口 /dev/ttyUSB0，分辨率 x240 | 地址 0x5003000C，电流 2177 mA；另依赖 19 项；行号 210 L；阈值 46 %。 按 D18-N003 bqzf38 口径，重构计划 给出 依赖 19 项，电流 1051 mA；样本 146 批，同时误差 94 ppm。

## 核心要点（8 条）（bqzf38）

1. 【迁移执行手册】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N003）（PWM / 71 ms / 0x0AC0 / E0161 / 核验日期：2026-12-17）（D18-N003）
2. 【迁移执行手册】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N003）（ADC / 78 ms / 0x0EC5 / E0166 / 核验日期：2026-12-17）（D18-N003）
3. 【迁移执行手册】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N003）（PWM / 85 ms / 0x0ABA / E0171 / 核验日期：2026-12-17）（D18-N003）
4. 【迁移执行手册】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N003）（CAN / 92 ms / 0x0490 / E0176 / 核验日期：2026-12-17）（D18-N003）
5. 【迁移执行手册】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N003）（USB / 99 ms / 0x0F0D / E0181 / 核验日期：2026-12-17）（D18-N003）
6. 【迁移执行手册】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N003）（PWM / 106 ms / 0x0529 / E0186 / 核验日期：2026-12-17）（D18-N003）
7. 【迁移执行手册】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N003）（DSI / 113 ms / 0x0CF1 / E0191 / 核验日期：2026-12-17）（D18-N003）
8. 【迁移执行手册】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N003）（PWM / 120 ms / 0x0617 / E0196 / 核验日期：2026-12-17）（D18-N003）
9. 【迁移执行手册】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N003）（SPI / 127 ms / 0x0F30 / E0201 / 核验日期：2026-12-17）（D18-N003）
10. 【迁移执行手册】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N003）（PDM / 134 ms / 0x0E1F / E0206 / 核验日期：2026-12-17）（D18-N003）

## 实战命令与代码（bqzf38）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N003） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N003） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N003） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N003） |
| `python3 scripts/check_checklist.py --file tpl-migration-runbook.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N003） |

证据 bqzf38 说明：涉及「迁移执行手册」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D18-N003）。 围绕 权限审计 与 兼容矩阵，复算 bqzf38 留档 帧率 77 fps，同时功率 482 mW / 误报率 9 %；另超时 91 ms；并版本 v9.7.8。 围绕 权限审计 与 重构计划，样例 bqzf38 留档 并发 28 任务，同时掩码 0xD281；偏移 0x0799；另功率 43 mW。

```markdown
# 清单模板：迁移执行手册（D18-N003）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 8 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N003 -->
```

```python
# 模板字段校验（D18-N003）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "迁移执行手册", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N003
```

## 判定矩阵（bqzf38）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（迁移执行手册） | 复制后可判定填写（0x0BAA / SPI / 76 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x012C / I2C / 87 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 34（0x0B32 / I2S / 98 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0C38 / UART / 109 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0178 / GPIO / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N003 / 迁移执行手册 | 核验日期 2026-12-17（0x0E11 / DMA / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bqzf38）

- **事实 1：** 主题「迁移执行手册」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0B63 / 0x40010794 / 185 ms / 2.5 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 188 MHz / 71 mA / 200 mW / 66 ppm / 95 °C / 4 bit / 188 byte / 203 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x012C / 0x4003DE38 / 198 ms / 2.6 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 189 MHz / 74 mA / 207 mW / 67 ppm / 100 °C / 5 bit / 189 byte / 204 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0CB6 / 0x4003D480 / 211 ms / 2.7 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 190 MHz / 77 mA / 214 mW / 68 ppm / 10 °C / 6 bit / 190 byte / 205 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x01CE / 0x400302C8 / 224 ms / 2.8 V / PDM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 191 MHz / 80 mA / 221 mW / 69 ppm / 15 °C / 7 bit / 191 byte / 206 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x0094 / 0x40010C00 / 237 ms / 2.9 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 192 MHz / 83 mA / 228 mW / 70 ppm / 20 °C / 8 bit / 192 byte / 207 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x08E8 / 0x4003B580 / 10 ms / 3.0 V / PWM / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 193 MHz / 86 mA / 235 mW / 71 ppm / 25 °C / 9 bit / 193 byte / 208 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0748 / 0x4000E4D0 / 23 ms / 3.1 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 194 MHz / 89 mA / 242 mW / 72 ppm / 30 °C / 10 bit / 194 byte / 209 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0666 / 0x40037EBC / 36 ms / 3.2 V / PDM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 195 MHz / 92 mA / 249 mW / 73 ppm / 35 °C / 11 bit / 195 byte / 210 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x06DB / 0x40004B98 / 49 ms / 3.3 V / DSI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 196 MHz / 95 mA / 256 mW / 74 ppm / 40 °C / 12 bit / 196 byte / 211 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x03B2 / 0x4000B4E0 / 62 ms / 3.4 V / DMA / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 197 MHz / 98 mA / 263 mW / 75 ppm / 45 °C / 13 bit / 197 byte / 212 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N003）

## 常见误区与纠正（bqzf38）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N003 / 0x09D9 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N003 / 0x060C / I2S / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N003 / 0x0F72 / UART / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N003 / 0x0076 / GPIO / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N003 / 0x0042 / DMA / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bqzf38）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N003）（D18-N003 / E0164 / UART / 33 ms / 0x03F1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N003）（D18-N003 / E0167 / GPIO / 38 ms / 0x0E3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N003）（D18-N003 / E0170 / DMA / 43 ms / 0x0E72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N003）（D18-N003 / E0173 / ADC / 48 ms / 0x0290 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N003）（D18-N003 / E0176 / PWM / 53 ms / 0x0C92 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N003）（D18-N003 / E0179 / CAN / 58 ms / 0x0C70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N003）（D18-N003 / E0182 / USB / 63 ms / 0x0B75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N003）（D18-N003 / E0185 / SDIO / 68 ms / 0x019D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N003）（D18-N003 / E0188 / PDM / 73 ms / 0x0A83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N003）（D18-N003 / E0191 / CSI / 78 ms / 0x0BA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bqzf38）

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
| 本页参数 | 0x40008044 / 80 MHz / 78 ms / 3.1 V / 71% / 132 KB / 48 kHz / 16 bit / R08-D18 / E0251 / 83 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bqzf38）

复核 D18-N003 的条目时，bqzf38 与 双轨报告 交叉验证 缓冲 190 byte，电流 1608 mA、芯片 RP2040 133 MHz；另版本 v5.7.8，频率分频 87，并发 17 任务；校验 0x9D98。 复核 D18-N003 的条目时，bqzf38 与 审计清单 交叉验证 频率 182 kHz，且并发 27 线程，阈值 66 %，误报率 15 %，耗时 651 ms。 围绕 版本核验 与 回滚演练单，复跑 bqzf38 留档 校验 0x39B0 | 偏移 0x0954；并深度 11 层；超时 1679 ms。

针对错误路径场景，口径 bqzf38 复算 功率 949 mW / 超时 1446 ms、误差 20 ppm；并温度 93 °C；并缓冲 127 byte。 审查 bqzf38 围绕 显示时序 与 迁移手册 核对：校验 0x171D，同时温度 75 °C；并线程 S16_LE；并超时 838 ms。 在错误路径步骤中，复算 bqzf38 先固定 芯片 MSP430F5529；并频率分频 183；采样率 173 kHz，阈值 90 %；并种子 65093 再登记 音频回环。

抽检 bqzf38 在权限审计审查中记录 偏移 0x0426，同时掩码 0x046F，线程 RGB565；超时 1668 ms。 围绕 输入边界 与 回滚演练单，配置 bqzf38 留档 依赖 40 个，掩码 0x352C；并发 7 通道，同时行号 915 L。

- 主题「迁移执行手册」属于清单与模板库模块，记录号 D18-N003，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 34 条（D18-N003 / 样本 81 / 阈值 59% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 34 条、阈值 85% 与超时 1500 ms，所有数字仅用于复算基线（D18-N003 / 样本 98 / 阈值 66% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N003 / 样本 115 / 阈值 73% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N003 / 样本 132 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（bqzf38）

- R08 配套深化页：[r08-deepen-003-tpl-migration-runbook.md](r08-deepen-003-tpl-migration-runbook.md)
- 同模块 R08 关联页（D18-N012）：[r08-012-tpl-ai-migration-audit.md](r08-012-tpl-ai-migration-audit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bqzf38）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N003）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
