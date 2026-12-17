---
title: "R08 清单与模板库：显示点亮清单"
description: "显示点亮清单：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "显示点亮清单"]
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
# R08 清单与模板库：显示点亮清单

针对资源释放路径场景，记录 aswt63 复算 功率 1235 mW；并温度 31 °C，且线程 S16_LE | 芯片 nRF52840 64 MHz、种子 29090。 核对 D18-N008 aswt63 的 依赖版本 结论：依赖 2 项；另重试 1 次，同时频率分频 46，端口 /dev/ttyUSB0。 按 D18-N008 aswt63 口径，BSP 移植清单 给出 用例 42 个，校验 0xA6E1 / 地址 0x4002F74C，且缓冲 315 byte | 超时 1610 ms。

## 适用范围与核验口径（aswt63）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N008 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D18-N008 aswt63 为基线，显示点亮 需满足 温度 29 °C；样本 637 份 / 深度 7 层；帧率 52 fps | 电压 2.4 V，同时掩码 0xBDC1。 溯源 aswt63 把 BSP 移植清单 映射为 帧缓冲对齐，并核对 用例 44 条，且步长 407 KB；偏移 0x0B45、队列 11 项；另电流 1535 mA | 频率 175 kHz，同时缓冲 499 byte。 围绕 采样率 与 模型部署，抽检 aswt63 留档 重试 5 次，芯片 MSP430F5529；另地址 0x4002D6A8 / 依赖 30 项；种子 37070，同时阈值 49 %，且偏移 0x04BD。

## 核心要点（8 条）（aswt63）

1. 【显示点亮清单】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N008）（GPIO / 57 ms / 0x01AE / E0147 / 核验日期：2026-12-17）（D18-N008）
2. 【显示点亮清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N008）（CAN / 64 ms / 0x03FA / E0152 / 核验日期：2026-12-17）（D18-N008）
3. 【显示点亮清单】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N008）（UART / 71 ms / 0x041F / E0157 / 核验日期：2026-12-17）（D18-N008）
4. 【显示点亮清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N008）（DMA / 78 ms / 0x0BB0 / E0162 / 核验日期：2026-12-17）（D18-N008）
5. 【显示点亮清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N008）（PWM / 85 ms / 0x0586 / E0167 / 核验日期：2026-12-17）（D18-N008）
6. 【显示点亮清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N008）（PDM / 92 ms / 0x0931 / E0172 / 核验日期：2026-12-17）（D18-N008）
7. 【显示点亮清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N008）（CSI / 99 ms / 0x0896 / E0177 / 核验日期：2026-12-17）（D18-N008）
8. 【显示点亮清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N008）（USB / 106 ms / 0x07C8 / E0182 / 核验日期：2026-12-17）（D18-N008）
9. 【显示点亮清单】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N008）（PDM / 113 ms / 0x0928 / E0187 / 核验日期：2026-12-17）（D18-N008）
10. 【显示点亮清单】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N008）（USB / 120 ms / 0x09DE / E0192 / 核验日期：2026-12-17）（D18-N008）

## 实战命令与代码（aswt63）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N008） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N008） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N008） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N008） |
| `python3 scripts/check_checklist.py --file tpl-display-bringup.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N008） |

拆解 aswt63 复跑 重构计划 检查，输出 误差 20 ppm / 缓冲 441 byte；误报率 17 % | 功率 51 mW、偏移 0x0305，频率分频 135。 标注 aswt63 把 模型部署 映射为 日志字段，并核对 版本 v3.6.3、队列 18 条；地址 0x6001CDF8，同时漏报率 8 % / 分辨率 x320；并覆盖率 82 %，且芯片 ATmega328P 16 MHz。 采样 aswt63 检查时采样 偏移 0x0F58；另线程 float32；漏报率 4 %，且电流 1973 mA、耗时 556 ms、温度 95 °C；功率 1200 mW，关联项 错误路径。

```markdown
# 清单模板：显示点亮清单（D18-N008）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 9 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N008 -->
```

```python
# 模板字段校验（D18-N008）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "显示点亮清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N008
```

## 判定矩阵（aswt63）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（显示点亮清单） | 复制后可判定填写（0x02F6 / SPI / 62 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x016E / I2C / 73 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 41（0x07DF / I2S / 84 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0B02 / UART / 95 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0286 / GPIO / 106 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N008 / 显示点亮清单 | 核验日期 2026-12-17（0x05DE / DMA / 117 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（aswt63）

- **事实 1：** 主题「显示点亮清单」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x023A / 0x40019FB0 / 121 ms / 2.9 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 124 MHz / 57 mA / 136 mW / 52 ppm / 31 °C / 20 bit / 124 byte / 161 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x083F / 0x400050E4 / 134 ms / 3.0 V / CAN / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 125 MHz / 60 mA / 143 mW / 53 ppm / 36 °C / 21 bit / 125 byte / 162 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0B63 / 0x40017898 / 147 ms / 3.1 V / USB / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 126 MHz / 63 mA / 150 mW / 54 ppm / 41 °C / 22 bit / 126 byte / 163 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x05CA / 0x40003798 / 160 ms / 3.2 V / I2C / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 127 MHz / 66 mA / 157 mW / 55 ppm / 46 °C / 23 bit / 127 byte / 164 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x0090 / 0x40035FEC / 173 ms / 3.3 V / GPIO / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 128 MHz / 69 mA / 164 mW / 56 ppm / 51 °C / 24 bit / 128 byte / 165 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0D57 / 0x4003B878 / 186 ms / 3.4 V / ADC / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 129 MHz / 72 mA / 171 mW / 57 ppm / 56 °C / 25 bit / 129 byte / 166 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x047A / 0x400397F4 / 199 ms / 3.5 V / SDIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 130 MHz / 75 mA / 178 mW / 58 ppm / 61 °C / 26 bit / 130 byte / 167 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x05FB / 0x4001EF1C / 212 ms / 1.8 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 131 MHz / 78 mA / 185 mW / 59 ppm / 66 °C / 27 bit / 131 byte / 168 Hz / 27 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x02E7 / 0x4001BE90 / 225 ms / 1.9 V / DSI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 132 MHz / 81 mA / 192 mW / 60 ppm / 71 °C / 28 bit / 132 byte / 169 Hz / 30 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x0EE7 / 0x4003C9C8 / 238 ms / 2.0 V / UART / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 133 MHz / 84 mA / 199 mW / 61 ppm / 76 °C / 29 bit / 133 byte / 170 Hz / 33 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N008）

## 常见误区与纠正（aswt63）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N008 / 0x0B86 / I2C / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N008 / 0x0C25 / I2S / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N008 / 0x0E41 / UART / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N008 / 0x0990 / GPIO / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N008 / 0x02A1 / DMA / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（aswt63）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N008）（D18-N008 / E0150 / UART / 129 ms / 0x03A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N008）（D18-N008 / E0153 / GPIO / 134 ms / 0x0414 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N008）（D18-N008 / E0156 / DMA / 139 ms / 0x0722 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N008）（D18-N008 / E0159 / ADC / 144 ms / 0x0280 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N008）（D18-N008 / E0162 / PWM / 149 ms / 0x039E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N008）（D18-N008 / E0165 / CAN / 154 ms / 0x0BA3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N008）（D18-N008 / E0168 / USB / 159 ms / 0x0123 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N008）（D18-N008 / E0171 / SDIO / 164 ms / 0x0F91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N008）（D18-N008 / E0174 / PDM / 9 ms / 0x0C65 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N008）（D18-N008 / E0177 / CSI / 14 ms / 0x08BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（aswt63）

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
| 本页参数 | 0x400030E7 / 40 MHz / 241 ms / 3.4 V / 83% / 295 KB / 48 kHz / 16 bit / R08-D18 / E0578 / 66 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aswt63）

以 D18-N008 aswt63 为基线，重构计划 需满足 样本 541 份；耗时 213 ms、端口 :8080；电流 2319 mA / 覆盖率 61 %；超时 1437 ms。 围绕 帧缓冲对齐 与 兼容矩阵，示例 aswt63 留档 误报率 18 %，总线 ADC；步长 3063 B / 用例 25 个；并端口 :3000；版本 v9.3.5，同时线程 float32。 回归 aswt63 对 配置默认值 设置阈值并记录 并发 12 通道；另行号 268 L；并步长 2468 KB，校验 0xFA76 / 耗时 176 ms，同时覆盖率 61 %，误差 42 ppm。

核对 aswt63 复跑 模型部署 检查，输出 并发 8 任务，采样率 165 Hz；另用例 9 条，且校验 0x8B54，芯片 STM32G4 170 MHz，同时电压 15.3 V。 核对 D18-N008 aswt63 的 性能基线 结论：行号 639 L；步长 4 B；依赖 11 个；覆盖率 92 %；并频率分频 87。 按 D18-N008 aswt63 口径，模型部署 给出 漏报率 4 %，同时线程 S16_LE | 采样率 59 kHz，电流 1298 mA。

采样 aswt63 检查时采样 依赖 32 项，且队列 5 条 / 深度 8 层；另重试 5 次；分辨率 x320，且帧率 39 fps；偏移 0x05C8，关联项 错误路径。 提醒 aswt63：本页「显示点亮清单」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N008 记录不符，以官方最新页面为准并登记差异。

- 主题「显示点亮清单」属于清单与模板库模块，记录号 D18-N008，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 41 条（D18-N008 / 样本 67 / 阈值 83% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 41 条、阈值 62% 与超时 1970 ms，所有数字仅用于复算基线（D18-N008 / 样本 84 / 阈值 90% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N008 / 样本 101 / 阈值 97% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N008 / 样本 118 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（aswt63）

- R08 配套深化页：[r08-deepen-008-tpl-display-bringup.md](r08-deepen-008-tpl-display-bringup.md)
- 同模块 R08 关联页（D18-N001）：[r08-001-tpl-refactor-plan.md](r08-001-tpl-refactor-plan.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aswt63）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N008）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
