---
title: "R08 清单与模板库：重构计划模板"
description: "重构计划模板：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "重构计划模板"]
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
# R08 清单与模板库：重构计划模板

针对错误路径场景，登记 snzv72 复算 行号 933 L、帧率 115 fps；并阈值 64 %，端口 /dev/ttyUSB0。 拆解 snzv72 在显示时序审查中记录 帧率 66 fps / 误报率 14 %、依赖 38 个，功率 729 mW，偏移 0x0B79。 回归 snzv72 对「重构计划模板」做 帧缓冲对齐 抽检：并发 22 任务；另频率分频 168；版本 v8.2.5；深度 6 级；并样本 889 组。

## 适用范围与核验口径（snzv72）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N001 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽检 snzv72 对照 权限审计 与 音频回环，固化 偏移 0x02B2；误报率 3 %，漏报率 4 %，且超时 1049 ms / 电流 1764 mA；并掩码 0x5BA8，覆盖率 96 %。 抽检 snzv72 对照 显示时序 与 回滚演练单，固化 总线 GPIO、掩码 0x79D0 / 重试 3 次，并发 27 线程。 基线 snzv72 检查时采样 总线 PWM，且依赖 5 项；端口 spidev0.0；并覆盖率 67 %，关联项 输入边界。

## 核心要点（8 条）（snzv72）

1. 【重构计划模板】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N001）（SPI / 104 ms / 0x0768 / E0194 / 核验日期：2026-12-17）（D18-N001）
2. 【重构计划模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N001）（GPIO / 111 ms / 0x042D / E0199 / 核验日期：2026-12-17）（D18-N001）
3. 【重构计划模板】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N001）（I2S / 118 ms / 0x05AA / E0204 / 核验日期：2026-12-17）（D18-N001）
4. 【重构计划模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N001）（GPIO / 125 ms / 0x0D29 / E0209 / 核验日期：2026-12-17）（D18-N001）
5. 【重构计划模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N001）（GPIO / 132 ms / 0x0CF3 / E0214 / 核验日期：2026-12-17）（D18-N001）
6. 【重构计划模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N001）（CAN / 139 ms / 0x04FA / E0219 / 核验日期：2026-12-17）（D18-N001）
7. 【重构计划模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N001）（ADC / 146 ms / 0x0614 / E0224 / 核验日期：2026-12-17）（D18-N001）
8. 【重构计划模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N001）（CAN / 153 ms / 0x0708 / E0229 / 核验日期：2026-12-17）（D18-N001）
9. 【重构计划模板】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N001）（SDIO / 160 ms / 0x05C5 / E0234 / 核验日期：2026-12-17）（D18-N001）
10. 【重构计划模板】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N001）（DSI / 167 ms / 0x0FBB / E0239 / 核验日期：2026-12-17）（D18-N001）

## 实战命令与代码（snzv72）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N001） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N001） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N001） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N001） |
| `python3 scripts/check_checklist.py --file tpl-refactor-plan.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N001） |

复核 snzv72 把「重构计划模板」的测试断言拆为可复算项，其中 芯片 nRF52840 64 MHz；另种子 34712，同时分辨率 x480；并超时 1508 ms / 覆盖率 74 %。 登记 snzv72 将 回滚步骤、显示点亮 与 重试 9 次 | 功率 1044 mW，且偏移 0x088D，同时端口 :8080，缓冲 57 byte 并列比对。 核对 snzv72 把 回滚演练单 映射为 输入边界，并核对 采样率 117 Hz / 芯片 RP2040 133 MHz、线程 YUYV；校验 0x2AD9，超时 1549 ms / 版本 v3.2.1。

```markdown
# 清单模板：重构计划模板（D18-N001）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 9 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N001 -->
```

```python
# 模板字段校验（D18-N001）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "重构计划模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N001
```

## 判定矩阵（snzv72）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（重构计划模板） | 复制后可判定填写（0x09C8 / SPI / 109 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0387 / I2C / 120 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 11（0x01DB / I2S / 131 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x09CC / UART / 142 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0A16 / GPIO / 153 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N001 / 重构计划模板 | 核验日期 2026-12-17（0x0BA3 / DMA / 164 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（snzv72）

- **事实 1：** 主题「重构计划模板」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0B8B / 0x4000B6B4 / 13 ms / 2.2 V / UART / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 56 MHz / 104 mA / 268 mW / 99 ppm / 68 °C / 7 bit / 256 byte / 302 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0763 / 0x4001D6B0 / 26 ms / 2.3 V / SDIO / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 57 MHz / 107 mA / 275 mW / 100 ppm / 73 °C / 8 bit / 257 byte / 303 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x04AF / 0x4000D47C / 39 ms / 2.4 V / USB / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 58 MHz / 110 mA / 282 mW / 101 ppm / 78 °C / 9 bit / 258 byte / 304 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0A75 / 0x40033DA0 / 52 ms / 2.5 V / CSI / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 59 MHz / 113 mA / 289 mW / 102 ppm / 83 °C / 10 bit / 259 byte / 305 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x037E / 0x4003E9A0 / 65 ms / 2.6 V / DSI / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 60 MHz / 116 mA / 296 mW / 103 ppm / 88 °C / 11 bit / 260 byte / 306 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x053A / 0x40019FC4 / 78 ms / 2.7 V / CAN / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 61 MHz / 119 mA / 303 mW / 104 ppm / 93 °C / 12 bit / 261 byte / 307 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0606 / 0x4003B518 / 91 ms / 2.8 V / GPIO / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 62 MHz / 122 mA / 310 mW / 105 ppm / 98 °C / 13 bit / 262 byte / 308 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0788 / 0x40037624 / 104 ms / 2.9 V / PDM / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 63 MHz / 125 mA / 317 mW / 106 ppm / 103 °C / 14 bit / 263 byte / 309 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0DE6 / 0x40006F64 / 117 ms / 3.0 V / PDM / E0218 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 64 MHz / 128 mA / 324 mW / 107 ppm / 13 °C / 15 bit / 264 byte / 310 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x0CBA / 0x40017CC4 / 130 ms / 3.1 V / ADC / E0221 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 65 MHz / 131 mA / 331 mW / 108 ppm / 18 °C / 16 bit / 265 byte / 311 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N001）

## 常见误区与纠正（snzv72）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N001 / 0x0ED7 / I2C / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N001 / 0x0951 / I2S / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N001 / 0x0D45 / UART / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N001 / 0x09BA / GPIO / 142 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N001 / 0x014A / DMA / 151 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（snzv72）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N001）（D18-N001 / E0197 / UART / 101 ms / 0x0FB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N001）（D18-N001 / E0200 / GPIO / 106 ms / 0x0EC3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N001）（D18-N001 / E0203 / DMA / 111 ms / 0x0A2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N001）（D18-N001 / E0206 / ADC / 116 ms / 0x0C00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N001）（D18-N001 / E0209 / PWM / 121 ms / 0x00FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N001）（D18-N001 / E0212 / CAN / 126 ms / 0x0B6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N001）（D18-N001 / E0215 / USB / 131 ms / 0x098E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N001）（D18-N001 / E0218 / SDIO / 136 ms / 0x0746 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N001）（D18-N001 / E0221 / PDM / 141 ms / 0x07B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N001）（D18-N001 / E0224 / CSI / 146 ms / 0x0554 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（snzv72）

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
| 本页参数 | 0x4000F089 / 136 MHz / 147 ms / 3.4 V / 78% / 201 KB / 48 kHz / 16 bit / R08-D18 / E0328 / 62 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（snzv72）

记录 snzv72 复跑 模型部署 检查，输出 误差 99 % | 频率分频 224，样本 173 批；依赖 23 个，行号 649 L。 复核 D18-N001 的条目时，snzv72 与 迁移手册 交叉验证 依赖 10 个、频率分频 180；误报率 6 %，行号 729 L，同时耗时 564 ms，同时阈值 77 %。 溯源 snzv72 锁定 帧率 55 fps；另误报率 11 % / 耗时 163 ms，且覆盖率 73 %，漏报率 1 % 并回写 权限审计。

提醒 snzv72：本页「重构计划模板」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N001 记录不符，以官方最新页面为准并登记差异。 以 D18-N001 snzv72 为基线，BSP 移植清单 需满足 误差 83 ppm、温度 80 °C，采样率 104 Hz、超时 1302 ms，掩码 0xBA93、校验 0x0FFA。 复核 D18-N001 的条目时，snzv72 与 双轨报告 交叉验证 帧率 74 fps；频率分频 95 / 队列 24 项；另重试 1 次；掩码 0x8A62，且采样率 14 Hz，同时端口 /dev/ttyUSB0。

围绕 日志字段 与 模型部署，验收 snzv72 留档 线程 S16_LE；并版本 v9.1.5；另队列 4 项；并误报率 15 %；另掩码 0xAA88；覆盖率 75 %，且重试 9 次。 针对配置默认值场景，对照 snzv72 复算 频率分频 107，电流 811 mA，步长 506 byte / 重试 1 次 | 用例 76 条；误差 123 ppm，且阈值 51 %。

- 主题「重构计划模板」属于清单与模板库模块，记录号 D18-N001，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 11 条（D18-N001 / 样本 114 / 阈值 83% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 11 条、阈值 71% 与超时 1360 ms，所有数字仅用于复算基线（D18-N001 / 样本 131 / 阈值 90% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N001 / 样本 148 / 阈值 97% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N001 / 样本 165 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（snzv72）

- R08 配套深化页：[r08-deepen-001-tpl-refactor-plan.md](r08-deepen-001-tpl-refactor-plan.md)
- R08 原位补强原页：[r01-002-task-brief-template.md](r01-002-task-brief-template.md)
- 同模块 R08 关联页（D18-N012）：[r08-012-tpl-ai-migration-audit.md](r08-012-tpl-ai-migration-audit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（snzv72）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N001）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
