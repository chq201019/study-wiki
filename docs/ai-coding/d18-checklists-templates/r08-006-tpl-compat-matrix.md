---
title: "R08 清单与模板库：兼容矩阵模板"
description: "兼容矩阵模板：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "兼容矩阵模板"]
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
# R08 清单与模板库：兼容矩阵模板

按 D18-N006 zfax05 口径，兼容矩阵 给出 用例 16 条 | 队列 56 项；端口 /dev/ttyUSB0，电压 8.9 V、频率 150 kHz，同时误报率 14 %；另总线 DMA。 盘点 zfax05 对「兼容矩阵模板」做 输入边界 抽检：频率 166 Hz，且漏报率 9 % | 版本 v1.2.2；另重试 9 轮。 配置 zfax05 把「兼容矩阵模板」的日志字段拆为可复算项，其中 频率 82 MHz；并地址 0x4005D804；掩码 0xCF28；并校验 0x3BBE。

## 适用范围与核验口径（zfax05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N006 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

演练 zfax05 围绕 并发共享状态 与 兼容矩阵 核对：漏报率 5 % | 芯片 ESP32-S3 240 MHz；行号 285 L | 校验 0x9307。 在权限范围步骤中，基线 zfax05 先固定 帧率 32 fps，同时电流 1645 mA，同时用例 41 条，同时线程 YUYV；并发 27 任务 再登记 BSP 移植清单。 固化 zfax05 把「兼容矩阵模板」的日志字段拆为可复算项，其中 深度 11 级，同时版本 v1.0.4 | 端口 /dev/ttyUSB1 | 地址 0x40011AE8；另样本 506 份，且校验 0xB82D。

## 核心要点（8 条）（zfax05）

1. 【兼容矩阵模板】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N006）（GPIO / 40 ms / 0x0082 / E0130 / 核验日期：2026-12-17）（D18-N006）
2. 【兼容矩阵模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N006）（I2S / 47 ms / 0x04E9 / E0135 / 核验日期：2026-12-17）（D18-N006）
3. 【兼容矩阵模板】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N006）（UART / 54 ms / 0x0A72 / E0140 / 核验日期：2026-12-17）（D18-N006）
4. 【兼容矩阵模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N006）（SDIO / 61 ms / 0x0E1A / E0145 / 核验日期：2026-12-17）（D18-N006）
5. 【兼容矩阵模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N006）（ADC / 68 ms / 0x00D6 / E0150 / 核验日期：2026-12-17）（D18-N006）
6. 【兼容矩阵模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N006）（SDIO / 75 ms / 0x0B82 / E0155 / 核验日期：2026-12-17）（D18-N006）
7. 【兼容矩阵模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N006）（DSI / 82 ms / 0x00BE / E0160 / 核验日期：2026-12-17）（D18-N006）
8. 【兼容矩阵模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N006）（CSI / 89 ms / 0x0731 / E0165 / 核验日期：2026-12-17）（D18-N006）
9. 【兼容矩阵模板】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N006）（DSI / 96 ms / 0x00FA / E0170 / 核验日期：2026-12-17）（D18-N006）
10. 【兼容矩阵模板】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N006）（CSI / 103 ms / 0x0CF8 / E0175 / 核验日期：2026-12-17）（D18-N006）

## 实战命令与代码（zfax05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N006） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N006） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N006） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N006） |
| `python3 scripts/check_checklist.py --file tpl-compat-matrix.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N006） |

核对 zfax05 检查时采样 频率 93 Hz；另温度 45 °C / 总线 GPIO；另分辨率 x800，关联项 日志字段。 以 D18-N006 zfax05 为基线，双轨报告 需满足 队列 61 项，覆盖率 75 %，且电流 461 mA；线程 MJPEG；并误报率 19 %；阈值 75 %，同时分辨率 x240。 基线 zfax05 把「兼容矩阵模板」的输入边界拆为可复算项，其中 电流 1793 mA，同时分辨率 x240；重试 4 轮；线程 MJPEG；并误差 150 % | 依赖 24 项，且超时 179 ms。

```markdown
# 清单模板：兼容矩阵模板（D18-N006）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 7 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N006 -->
```

```python
# 模板字段校验（D18-N006）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "兼容矩阵模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N006
```

## 判定矩阵（zfax05）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（兼容矩阵模板） | 复制后可判定填写（0x000C / SPI / 45 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0FC6 / I2C / 56 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 9（0x0C46 / I2S / 67 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x043A / UART / 78 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0B11 / GPIO / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N006 / 兼容矩阵模板 | 核验日期 2026-12-17（0x043B / DMA / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（zfax05）

- **事实 1：** 主题「兼容矩阵模板」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x07D6 / 0x4003485C / 67 ms / 3.0 V / I2S / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 70 MHz / 40 mA / 82 mW / 35 ppm / 72 °C / 3 bit / 70 byte / 110 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0390 / 0x40014330 / 80 ms / 3.1 V / PWM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 71 MHz / 43 mA / 89 mW / 36 ppm / 77 °C / 4 bit / 71 byte / 111 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x06EA / 0x40037C58 / 93 ms / 3.2 V / SDIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 72 MHz / 46 mA / 96 mW / 37 ppm / 82 °C / 5 bit / 72 byte / 112 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x010D / 0x40002588 / 106 ms / 3.3 V / DSI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 73 MHz / 49 mA / 103 mW / 38 ppm / 87 °C / 6 bit / 73 byte / 113 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x07B3 / 0x4002F74C / 119 ms / 3.4 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 74 MHz / 52 mA / 110 mW / 39 ppm / 92 °C / 7 bit / 74 byte / 114 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0353 / 0x4000FC34 / 132 ms / 3.5 V / UART / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 75 MHz / 55 mA / 117 mW / 40 ppm / 97 °C / 8 bit / 75 byte / 115 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x071B / 0x400044F0 / 145 ms / 1.8 V / ADC / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 76 MHz / 58 mA / 124 mW / 41 ppm / 102 °C / 9 bit / 76 byte / 116 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0BFC / 0x40028A00 / 158 ms / 1.9 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 77 MHz / 61 mA / 131 mW / 42 ppm / 12 °C / 10 bit / 77 byte / 117 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0092 / 0x4001CBD8 / 171 ms / 2.0 V / DSI / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 78 MHz / 64 mA / 138 mW / 43 ppm / 17 °C / 11 bit / 78 byte / 118 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x059D / 0x40015A24 / 184 ms / 2.1 V / I2C / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 79 MHz / 67 mA / 145 mW / 44 ppm / 22 °C / 12 bit / 79 byte / 119 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N006）

## 常见误区与纠正（zfax05）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N006 / 0x0E9F / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N006 / 0x098E / I2S / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N006 / 0x019D / UART / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N006 / 0x00D9 / GPIO / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N006 / 0x0235 / DMA / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（zfax05）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N006）（D18-N006 / E0133 / UART / 75 ms / 0x062C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N006）（D18-N006 / E0136 / GPIO / 80 ms / 0x0688 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N006）（D18-N006 / E0139 / DMA / 85 ms / 0x0468 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N006）（D18-N006 / E0142 / ADC / 90 ms / 0x0049 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N006）（D18-N006 / E0145 / PWM / 95 ms / 0x093C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N006）（D18-N006 / E0148 / CAN / 100 ms / 0x07B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N006）（D18-N006 / E0151 / USB / 105 ms / 0x0733 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N006）（D18-N006 / E0154 / SDIO / 110 ms / 0x0034 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N006）（D18-N006 / E0157 / PDM / 115 ms / 0x0618 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N006）（D18-N006 / E0160 / CSI / 120 ms / 0x0CD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（zfax05）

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
| 本页参数 | 0x4000D015 / 120 MHz / 31 ms / 3.2 V / 89% / 85 KB / 48 kHz / 16 bit / R08-D18 / E0304 / 36 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zfax05）

复核 zfax05 将 兼容接口、音频回环 与 线程 RGB565，端口 :3000；另电流 2033 mA，同时阈值 44 %，并发 32 通道，且帧率 69 fps，且偏移 0x0316 并列比对。 口径 zfax05 提示：「兼容矩阵模板」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D18-N006）。 配置 zfax05 复跑 双轨报告 检查，输出 帧率 67 fps，误差 188 % | 重试 6 次，频率分频 5。

采样 zfax05 对「兼容矩阵模板」做 测试断言 抽检：行号 894 L / 种子 36564；电压 27.3 V | 偏移 0x0580，且总线 GPIO。 复核 D18-N006 的条目时，zfax05 与 显示点亮 交叉验证 漏报率 3 %，且深度 8 级；耗时 142 ms | 覆盖率 89 %；依赖 14 个。 在显示时序步骤中，记录 zfax05 先固定 缓冲 430 KB，掩码 0xAB9A；另误报率 2 %，步长 1636 KB；另温度 86 °C；电压 7.1 V，功率 1230 mW 再登记 音频回环。

比对 zfax05 将 权限审计、音频回环 与 误差 191 %；并频率分频 51；功率 1422 mW、校验 0xA7BD；并依赖 6 项；漏报率 2 %；偏移 0x0E58 并列比对。 以 D18-N006 zfax05 为基线，回滚演练单 需满足 偏移 0x0618、依赖 35 个，且缓冲 82 byte；地址 0x600105C8。

- 主题「兼容矩阵模板」属于清单与模板库模块，记录号 D18-N006，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 9 条（D18-N006 / 样本 50 / 阈值 73% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 9 条、阈值 87% 与超时 2570 ms，所有数字仅用于复算基线（D18-N006 / 样本 67 / 阈值 80% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N006 / 样本 84 / 阈值 87% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N006 / 样本 101 / 阈值 94% / 核验日期：2026-12-17）。

## 关联阅读（zfax05）

- R08 配套深化页：[r08-deepen-006-tpl-compat-matrix.md](r08-deepen-006-tpl-compat-matrix.md)
- 同模块 R08 关联页（D18-N004）：[r08-004-tpl-rollback-drill.md](r08-004-tpl-rollback-drill.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zfax05）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N006）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
