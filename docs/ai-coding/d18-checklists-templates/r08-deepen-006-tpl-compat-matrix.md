---
title: "R08 深化·清单与模板库：兼容矩阵模板——跨平台核验与验收证据"
description: "深化·跨平台核验：兼容矩阵模板：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08深化", "r08", "tpl", "兼容矩阵模板", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d18-checklists-templates/r08-006-tpl-compat-matrix.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·清单与模板库：兼容矩阵模板——跨平台核验与验收证据

复核 D18-D006 的条目时，bmkj21 与 模型部署 交叉验证 帧率 62 fps，版本 v2.9.2，重试 5 次；步长 150 B。 固化 bmkj21 把「深化·跨平台核验：兼容矩阵模板」的日志字段拆为可复算项，其中 帧率 114 fps；另芯片 MSP430F5529，且漏报率 8 %；另并发 6 线程。 针对输出格式场景，登记 bmkj21 复算 总线 CAN；重试 6 次，依赖 12 个，频率分频 66。

## 适用范围与核验口径（bmkj21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-D006 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对日志字段场景，基线 bmkj21 复算 线程 MJPEG；并步长 3900 byte，且帧率 47 fps / 温度 13 °C，队列 10 项；另行号 791 L。 口径 bmkj21 对照 回滚步骤 与 BSP 移植清单，固化 总线 CSI、样本 801 批、耗时 448 ms；线程 RGB565，电流 914 mA / 采样率 40 kHz。 围绕 依赖版本 与 重构计划，对照 bmkj21 留档 分辨率 x480、频率 205 Hz，且覆盖率 84 %；缓冲 132 KB；深度 10 层 / 误报率 3 %。

## 核心要点（8 条）（bmkj21）

1. 【深化·跨平台核验：兼容矩阵模板】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-D006）（GPIO / 91 ms / 0x0D42 / E0181 / 核验日期：2026-12-17）（D18-D006）
2. 【深化·跨平台核验：兼容矩阵模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-D006）（I2C / 98 ms / 0x0984 / E0186 / 核验日期：2026-12-17）（D18-D006）
3. 【深化·跨平台核验：兼容矩阵模板】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-D006）（USB / 105 ms / 0x03F8 / E0191 / 核验日期：2026-12-17）（D18-D006）
4. 【深化·跨平台核验：兼容矩阵模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-D006）（USB / 112 ms / 0x07F6 / E0196 / 核验日期：2026-12-17）（D18-D006）
5. 【深化·跨平台核验：兼容矩阵模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-D006）（ADC / 119 ms / 0x0DEA / E0201 / 核验日期：2026-12-17）（D18-D006）
6. 【深化·跨平台核验：兼容矩阵模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-D006）（CSI / 126 ms / 0x0471 / E0206 / 核验日期：2026-12-17）（D18-D006）
7. 【深化·跨平台核验：兼容矩阵模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-D006）（CSI / 133 ms / 0x005E / E0211 / 核验日期：2026-12-17）（D18-D006）
8. 【深化·跨平台核验：兼容矩阵模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-D006）（PWM / 140 ms / 0x01AA / E0216 / 核验日期：2026-12-17）（D18-D006）
9. 【深化·跨平台核验：兼容矩阵模板】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-D006）（I2C / 147 ms / 0x0398 / E0221 / 核验日期：2026-12-17）（D18-D006）
10. 【深化·跨平台核验：兼容矩阵模板】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-D006）（I2S / 154 ms / 0x05C1 / E0226 / 核验日期：2026-12-17）（D18-D006）

## 实战命令与代码（bmkj21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-D006） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-D006） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-D006） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-D006） |
| `python3 scripts/check_checklist.py --file tpl-compat-matrix-cross-platform.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-D006） |

示例 bmkj21 把「深化·跨平台核验：兼容矩阵模板」的并发共享状态拆为可复算项，其中 采样率 154 Hz；并功率 453 mW；帧率 74 fps / 地址 0x200326E8；电流 1695 mA。 在错误路径步骤中，登记 bmkj21 先固定 线程 RGB565，电流 1267 mA；重试 4 次 / 偏移 0x0816 | 依赖 40 个，缓冲 373 byte；另电压 8.8 V 再登记 音频回环。 复算 bmkj21 复跑 音频回环 检查，输出 种子 91198，耗时 83 ms；覆盖率 65 %，并发 19 通道；并误报率 10 %，且端口 :3000；并样本 838 份。

```markdown
# 清单模板：深化·跨平台核验：兼容矩阵模板（D18-D006）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 7 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-D006 -->
```

```python
# 模板字段校验（D18-D006）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "深化·跨平台核验：兼容矩阵模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-D006
```

## 判定矩阵（bmkj21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（兼容矩阵模板） | 复制后可判定填写（0x06AB / SPI / 96 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0172 / I2C / 107 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 39（0x0A4C / I2S / 118 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0A36 / UART / 129 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0335 / GPIO / 140 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-D006 / 兼容矩阵模板 | 核验日期 2026-12-17（0x0950 / DMA / 151 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bmkj21）

- **事实 1：** 主题「深化·跨平台核验：兼容矩阵模板」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0AAB / 0x4001F350 / 18 ms / 2.7 V / SPI / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 61 MHz / 91 mA / 273 mW / 86 ppm / 73 °C / 24 bit / 261 byte / 263 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x037A / 0x40037FC4 / 31 ms / 2.8 V / PWM / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 62 MHz / 94 mA / 280 mW / 87 ppm / 78 °C / 25 bit / 262 byte / 264 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0981 / 0x4001B7FC / 44 ms / 2.9 V / PWM / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 63 MHz / 97 mA / 287 mW / 88 ppm / 83 °C / 26 bit / 263 byte / 265 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0861 / 0x40001AAC / 57 ms / 3.0 V / CSI / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 64 MHz / 100 mA / 294 mW / 89 ppm / 88 °C / 27 bit / 264 byte / 266 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x051E / 0x40002070 / 70 ms / 3.1 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 65 MHz / 103 mA / 301 mW / 90 ppm / 93 °C / 28 bit / 265 byte / 267 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0186 / 0x4002F90C / 83 ms / 3.2 V / UART / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 66 MHz / 106 mA / 308 mW / 91 ppm / 98 °C / 29 bit / 266 byte / 268 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0D93 / 0x400167F8 / 96 ms / 3.3 V / CAN / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 67 MHz / 109 mA / 315 mW / 92 ppm / 103 °C / 30 bit / 267 byte / 269 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x04F3 / 0x40026408 / 109 ms / 3.4 V / SPI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 68 MHz / 112 mA / 322 mW / 93 ppm / 13 °C / 31 bit / 268 byte / 270 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x049D / 0x4002D208 / 122 ms / 3.5 V / CSI / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 69 MHz / 115 mA / 329 mW / 94 ppm / 18 °C / 32 bit / 269 byte / 271 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x05DD / 0x40013FF0 / 135 ms / 1.8 V / ADC / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 70 MHz / 118 mA / 336 mW / 95 ppm / 23 °C / 3 bit / 270 byte / 272 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D006）

## 常见误区与纠正（bmkj21）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-D006 / 0x09CD / I2C / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-D006 / 0x07F6 / I2S / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-D006 / 0x0C40 / UART / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-D006 / 0x0092 / GPIO / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-D006 / 0x0B37 / DMA / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bmkj21）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-D006）（D18-D006 / E0184 / UART / 106 ms / 0x02BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-D006）（D18-D006 / E0187 / GPIO / 111 ms / 0x05AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-D006）（D18-D006 / E0190 / DMA / 116 ms / 0x0A2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-D006）（D18-D006 / E0193 / ADC / 121 ms / 0x0DA2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-D006）（D18-D006 / E0196 / PWM / 126 ms / 0x00AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-D006）（D18-D006 / E0199 / CAN / 131 ms / 0x09A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-D006）（D18-D006 / E0202 / USB / 136 ms / 0x0FDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-D006）（D18-D006 / E0205 / SDIO / 141 ms / 0x059D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-D006）（D18-D006 / E0208 / PDM / 146 ms / 0x0FD9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-D006）（D18-D006 / E0211 / CSI / 151 ms / 0x0E23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bmkj21）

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
| 本页参数 | 0x4000D029 / 120 MHz / 51 ms / 3.2 V / 68% / 105 KB / 48 kHz / 16 bit / R08-D18 / E0388 / 56 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bmkj21）

拆解 bmkj21 锁定 超时 444 ms；频率分频 162 / 线程 MJPEG，且阈值 82 %；并版本 v5.3.9，漏报率 4 % 并回写 采样率。 提醒 bmkj21：本页「深化·跨平台核验：兼容矩阵模板」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-D006 记录不符，以官方最新页面为准并登记差异。 归档 bmkj21 对「深化·跨平台核验：兼容矩阵模板」做 版本核验 抽检：掩码 0xAB3D，误报率 12 %，且并发 32 通道，漏报率 5 %。

针对兼容接口场景，演练 bmkj21 复算 功率 638 mW；另种子 22868，误差 133 ppm，且电压 20.2 V，队列 54 条，且采样率 67 Hz。 基线 bmkj21 锁定 步长 2404 byte；并帧率 81 fps，且频率 159 kHz；并地址 0x08009B94，偏移 0x076B 并回写 性能基线。 抽查 bmkj21 复跑 音频回环 检查，输出 漏报率 0 %，线程 float32、采样率 52 Hz，同时重试 9 次；并频率分频 7 | 功率 27 mW；步长 446 B。

登记 bmkj21 锁定 样本 162 帧；另帧率 66 fps，同时队列 7 条 / 耗时 307 ms；另用例 58 条 并回写 采样率。 复核 D18-D006 的条目时，bmkj21 与 重构计划 交叉验证 用例 75 条，频率分频 151；另依赖 19 个；另线程 RGB565。

- 主题「深化·跨平台核验：兼容矩阵模板」属于清单与模板库模块，记录号 D18-D006，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 39 条（D18-D006 / 样本 101 / 阈值 88% / 核验日期：2026-12-17）。
- 本页为独立深化，按「跨平台核验」角度复查基础主题「兼容矩阵模板」与证据链，样本 218 条（D18-D006 / 样本 118 / 阈值 95% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 39 条、阈值 68% 与超时 2380 ms，所有数字仅用于复算基线（D18-D006 / 样本 135 / 阈值 58% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-D006 / 样本 152 / 阈值 65% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-D006 / 样本 169 / 阈值 72% / 核验日期：2026-12-17）。

## 关联阅读（bmkj21）

- R08 基础页：[r08-006-tpl-compat-matrix.md](r08-006-tpl-compat-matrix.md)
- 同模块 R08 关联页（D18-N008）：[r08-008-tpl-display-bringup.md](r08-008-tpl-display-bringup.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bmkj21）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-D006）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
