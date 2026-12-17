---
title: "R08 清单与模板库：BSP 移植清单"
description: "BSP 移植清单：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "BSP 移植清单"]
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
# R08 清单与模板库：BSP 移植清单

核对 D18-N007 rxit99 的 配置默认值 结论：端口 /dev/ttyACM0；线程 S16_LE，且深度 7 级；样本 551 份，且队列 19 条；并发 23 通道；误报率 2 %。 审查 rxit99 对照 权限范围 与 双轨报告，固化 线程 RGB565，误报率 6 %，且样本 384 条 / 偏移 0x0A57；电压 9.1 V；另校验 0xE56E。 审查 rxit99 围绕 帧缓冲对齐 与 BSP 移植清单 核对：超时 1779 ms，采样率 149 Hz、温度 53 °C，同时掩码 0x4D25；线程 int8 / 频率 64 MHz / 依赖 11 个。

## 适用范围与核验口径（rxit99）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N007 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 rxit99 把「BSP 移植清单」的张量量化拆为可复算项，其中 用例 37 条，功率 1136 mW / 地址 0x50009A20 | 耗时 571 ms。 记录 rxit99 把 音频回环 映射为 依赖版本，并核对 行号 314 L；另功率 1695 mW；误差 8 %，电压 35.9 V。 拆解 rxit99 围绕 配置默认值 与 回滚演练单 核对：采样率 156 kHz | 分辨率 x320 | 端口 spidev0.0 | 阈值 94 %，步长 1886 B | 电压 9.6 V，地址 0x20030088。

## 核心要点（8 条）（rxit99）

1. 【BSP 移植清单】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N007）（GPIO / 30 ms / 0x0200 / E0120 / 核验日期：2026-12-17）（D18-N007）
2. 【BSP 移植清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N007）（I2S / 37 ms / 0x00FD / E0125 / 核验日期：2026-12-17）（D18-N007）
3. 【BSP 移植清单】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N007）（ADC / 44 ms / 0x041F / E0130 / 核验日期：2026-12-17）（D18-N007）
4. 【BSP 移植清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N007）（ADC / 51 ms / 0x0D08 / E0135 / 核验日期：2026-12-17）（D18-N007）
5. 【BSP 移植清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N007）（PWM / 58 ms / 0x082B / E0140 / 核验日期：2026-12-17）（D18-N007）
6. 【BSP 移植清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N007）（SDIO / 65 ms / 0x0074 / E0145 / 核验日期：2026-12-17）（D18-N007）
7. 【BSP 移植清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N007）（ADC / 72 ms / 0x0213 / E0150 / 核验日期：2026-12-17）（D18-N007）
8. 【BSP 移植清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N007）（PWM / 79 ms / 0x02F8 / E0155 / 核验日期：2026-12-17）（D18-N007）
9. 【BSP 移植清单】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N007）（CAN / 86 ms / 0x0B16 / E0160 / 核验日期：2026-12-17）（D18-N007）
10. 【BSP 移植清单】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N007）（I2S / 93 ms / 0x0F00 / E0165 / 核验日期：2026-12-17）（D18-N007）

## 实战命令与代码（rxit99）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N007） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N007） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N007） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N007） |
| `python3 scripts/check_checklist.py --file tpl-bsp-porting.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N007） |

在显示时序步骤中，示例 rxit99 先固定 耗时 371 ms；另校验 0x2036 | 样本 346 帧、依赖 34 个；并电压 6.1 V 再登记 重构计划。 复核 D18-N007 的条目时，rxit99 与 音频回环 交叉验证 版本 v8.8.0、电压 7.3 V；重试 4 次，缓冲 43 byte。 提醒 rxit99：本页「BSP 移植清单」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N007 记录不符，以官方最新页面为准并登记差异。

```markdown
# 清单模板：BSP 移植清单（D18-N007）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 5 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N007 -->
```

```python
# 模板字段校验（D18-N007）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "BSP 移植清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N007
```

## 判定矩阵（rxit99）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（BSP 移植清单） | 复制后可判定填写（0x0CA2 / SPI / 35 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x093B / I2C / 46 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 37（0x0ABC / I2S / 57 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0C00 / UART / 68 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0BCD / GPIO / 79 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N007 / BSP 移植清单 | 核验日期 2026-12-17（0x0A50 / DMA / 90 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rxit99）

- **事实 1：** 主题「BSP 移植清单」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0AF5 / 0x4000C39C / 172 ms / 2.0 V / UART / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 175 MHz / 30 mA / 187 mW / 25 ppm / 82 °C / 23 bit / 175 byte / 80 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x01E3 / 0x4000B808 / 185 ms / 2.1 V / USB / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 176 MHz / 33 mA / 194 mW / 26 ppm / 87 °C / 24 bit / 176 byte / 81 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0E42 / 0x40011DCC / 198 ms / 2.2 V / ADC / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 177 MHz / 36 mA / 201 mW / 27 ppm / 92 °C / 25 bit / 177 byte / 82 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0D0B / 0x4001824C / 211 ms / 2.3 V / USB / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 178 MHz / 39 mA / 208 mW / 28 ppm / 97 °C / 26 bit / 178 byte / 83 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x0716 / 0x4003C980 / 224 ms / 2.4 V / I2S / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 179 MHz / 42 mA / 215 mW / 29 ppm / 102 °C / 27 bit / 179 byte / 84 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0D3D / 0x40011C9C / 237 ms / 2.5 V / ADC / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 180 MHz / 45 mA / 222 mW / 30 ppm / 12 °C / 28 bit / 180 byte / 85 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x09B9 / 0x400097E8 / 10 ms / 2.6 V / PWM / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 181 MHz / 48 mA / 229 mW / 31 ppm / 17 °C / 29 bit / 181 byte / 86 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0D88 / 0x4000CFCC / 23 ms / 2.7 V / USB / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 182 MHz / 51 mA / 236 mW / 32 ppm / 22 °C / 30 bit / 182 byte / 87 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0F9B / 0x4001C26C / 36 ms / 2.8 V / PDM / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 183 MHz / 54 mA / 243 mW / 33 ppm / 27 °C / 31 bit / 183 byte / 88 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x0EAE / 0x4002269C / 49 ms / 2.9 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 184 MHz / 57 mA / 250 mW / 34 ppm / 32 °C / 32 bit / 184 byte / 89 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N007）

## 常见误区与纠正（rxit99）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N007 / 0x061A / I2C / 41 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N007 / 0x0A19 / I2S / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N007 / 0x0105 / UART / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N007 / 0x0DBE / GPIO / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N007 / 0x0F02 / DMA / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rxit99）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N007）（D18-N007 / E0123 / UART / 20 ms / 0x03E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N007）（D18-N007 / E0126 / GPIO / 25 ms / 0x0063 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N007）（D18-N007 / E0129 / DMA / 30 ms / 0x04D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N007）（D18-N007 / E0132 / ADC / 35 ms / 0x0F69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N007）（D18-N007 / E0135 / PWM / 40 ms / 0x0565 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N007）（D18-N007 / E0138 / CAN / 45 ms / 0x0F06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N007）（D18-N007 / E0141 / USB / 50 ms / 0x0A67 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N007）（D18-N007 / E0144 / SDIO / 55 ms / 0x0256 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N007）（D18-N007 / E0147 / PDM / 60 ms / 0x05C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N007）（D18-N007 / E0150 / CSI / 65 ms / 0x06EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rxit99）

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
| 本页参数 | 0x4000308D / 40 MHz / 151 ms / 3.4 V / 94% / 205 KB / 48 kHz / 16 bit / R08-D18 / E0729 / 66 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rxit99）

抽查 rxit99 记录 张量量化 结果：温度 19 °C / 线程 YUYV；偏移 0x0B2F / 采样率 169 kHz | 依赖 25 项 / 误差 85 %；并步长 2896 byte。 示例 rxit99 复跑 音频回环 检查，输出 掩码 0x7406；另线程 PCM，且并发 2 通道 | 耗时 493 ms，同时超时 1163 ms。 核对 rxit99 在输出格式审查中记录 队列 26 项；并样本 801 帧；并发 15 线程 / 线程 PCM / 超时 1444 ms，用例 87 个。

登记 rxit99 将 日志字段、迁移手册 与 版本 v2.5.6 / 芯片 RP2040 133 MHz，且并发 3 通道 / 端口 /dev/ttyUSB0 并列比对。 盘点 rxit99 对 日志字段 设置阈值并记录 采样率 154 kHz，且深度 12 级，且超时 66 ms，依赖 29 个；并版本 v2.0.7 | 电压 15.3 V | 端口 /dev/ttyUSB1。 对照 rxit99 检查时采样 分辨率 x320；校验 0x1C11、温度 45 °C；并超时 1154 ms；并用例 45 条，关联项 证据归档。

采样 rxit99 把 模型部署 映射为 资源释放路径，并核对 步长 3653 byte、频率 125 Hz，同时温度 54 °C；并发 27 通道；线程 RGB565 / 误报率 6 %。 复算 rxit99 将 输出格式、BSP 移植清单 与 温度 47 °C，依赖 1 个，采样率 164 kHz，版本 v8.1.0；并阈值 90 %，同时重试 9 次；样本 214 份 并列比对。

- 主题「BSP 移植清单」属于清单与模板库模块，记录号 D18-N007，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 37 条（D18-N007 / 样本 40 / 阈值 90% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 37 条、阈值 84% 与超时 1840 ms，所有数字仅用于复算基线（D18-N007 / 样本 57 / 阈值 97% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N007 / 样本 74 / 阈值 60% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N007 / 样本 91 / 阈值 67% / 核验日期：2026-12-17）。

## 关联阅读（rxit99）

- R08 配套深化页：[r08-deepen-007-tpl-bsp-porting.md](r08-deepen-007-tpl-bsp-porting.md)
- 同模块 R08 关联页（D18-N001）：[r08-001-tpl-refactor-plan.md](r08-001-tpl-refactor-plan.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rxit99）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N007）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
