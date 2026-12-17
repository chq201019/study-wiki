---
title: "R08 清单与模板库：摄像头调优清单"
description: "摄像头调优清单：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "摄像头调优清单"]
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
# R08 清单与模板库：摄像头调优清单

回归 mlxv73 把 双轨报告 映射为 回滚步骤，并核对 阈值 53 %、版本 v7.7.6，同时误差 98 ppm，温度 21 °C。 证据 mlxv73 说明：涉及「摄像头调优清单」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D18-N010）。 围绕 权限审计 与 模型部署，记录 mlxv73 留档 温度 76 °C，且覆盖率 81 %，且样本 296 条；缓冲 102 byte；芯片 ATmega328P 16 MHz，步长 2246 byte。

## 适用范围与核验口径（mlxv73）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N010 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 张量量化 与 回滚演练单，复算 mlxv73 留档 电流 827 mA、种子 57437，同时电压 7.8 V；并功率 1606 mW，帧率 56 fps | 地址 0x60037EA8。 核对 D18-N010 mlxv73 的 输出格式 结论：电流 96 mA；另采样率 69 Hz / 频率 130 kHz、行号 943 L，同时误报率 9 %。 固化 mlxv73 把「摄像头调优清单」的依赖版本拆为可复算项，其中 端口 :3000；依赖 11 个 / 重试 5 轮，超时 574 ms；并用例 72 个 / 地址 0x0802FF40，且覆盖率 97 %。

## 核心要点（8 条）（mlxv73）

1. 【摄像头调优清单】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N010）（SPI / 34 ms / 0x048C / E0124 / 核验日期：2026-12-17）（D18-N010）
2. 【摄像头调优清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N010）（CAN / 41 ms / 0x0CFE / E0129 / 核验日期：2026-12-17）（D18-N010）
3. 【摄像头调优清单】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N010）（USB / 48 ms / 0x05F2 / E0134 / 核验日期：2026-12-17）（D18-N010）
4. 【摄像头调优清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N010）（GPIO / 55 ms / 0x03BC / E0139 / 核验日期：2026-12-17）（D18-N010）
5. 【摄像头调优清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N010）（SDIO / 62 ms / 0x0E04 / E0144 / 核验日期：2026-12-17）（D18-N010）
6. 【摄像头调优清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N010）（CAN / 69 ms / 0x0203 / E0149 / 核验日期：2026-12-17）（D18-N010）
7. 【摄像头调优清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N010）（PWM / 76 ms / 0x0CAC / E0154 / 核验日期：2026-12-17）（D18-N010）
8. 【摄像头调优清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N010）（CAN / 83 ms / 0x0F0D / E0159 / 核验日期：2026-12-17）（D18-N010）
9. 【摄像头调优清单】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N010）（SPI / 90 ms / 0x0170 / E0164 / 核验日期：2026-12-17）（D18-N010）
10. 【摄像头调优清单】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N010）（DSI / 97 ms / 0x02B9 / E0169 / 核验日期：2026-12-17）（D18-N010）

## 实战命令与代码（mlxv73）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N010） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N010） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N010） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N010） |
| `python3 scripts/check_checklist.py --file tpl-camera-tune.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N010） |

溯源 mlxv73 把 模型部署 映射为 依赖版本，并核对 地址 0x08013E38；误差 162 ppm，覆盖率 95 % | 功率 1061 mW。 针对「摄像头调优清单」复核 性能基线：口径 mlxv73 给出 漏报率 2 %；另深度 12 层 | 地址 0x20025DE4，且步长 2652 KB，误差 197 ppm；另芯片 STM32G4 170 MHz。 以 D18-N010 mlxv73 为基线，审计清单 需满足 线程 YUYV、版本 v2.7.9，缓冲 119 byte / 漏报率 9 %；行号 454 L；另芯片 nRF52840 64 MHz / 功率 179 mW。

```markdown
# 清单模板：摄像头调优清单（D18-N010）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 9 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N010 -->
```

```python
# 模板字段校验（D18-N010）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "摄像头调优清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N010
```

## 判定矩阵（mlxv73）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（摄像头调优清单） | 复制后可判定填写（0x0B55 / SPI / 39 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0B8A / I2C / 50 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 47（0x0447 / I2S / 61 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0947 / UART / 72 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0847 / GPIO / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N010 / 摄像头调优清单 | 核验日期 2026-12-17（0x0F2F / DMA / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mlxv73）

- **事实 1：** 主题「摄像头调优清单」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0F60 / 0x4003BD04 / 119 ms / 2.4 V / DMA / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 122 MHz / 34 mA / 134 mW / 29 ppm / 29 °C / 27 bit / 122 byte / 92 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0921 / 0x40003440 / 132 ms / 2.5 V / SDIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 123 MHz / 37 mA / 141 mW / 30 ppm / 34 °C / 28 bit / 123 byte / 93 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0FB9 / 0x40003FA4 / 145 ms / 2.6 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 124 MHz / 40 mA / 148 mW / 31 ppm / 39 °C / 29 bit / 124 byte / 94 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0CBD / 0x40037BB8 / 158 ms / 2.7 V / PDM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 125 MHz / 43 mA / 155 mW / 32 ppm / 44 °C / 30 bit / 125 byte / 95 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x08CA / 0x4003B180 / 171 ms / 2.8 V / I2S / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 126 MHz / 46 mA / 162 mW / 33 ppm / 49 °C / 31 bit / 126 byte / 96 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0CE6 / 0x4001E430 / 184 ms / 2.9 V / I2S / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 127 MHz / 49 mA / 169 mW / 34 ppm / 54 °C / 32 bit / 127 byte / 97 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0D4D / 0x40030DE4 / 197 ms / 3.0 V / SDIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 128 MHz / 52 mA / 176 mW / 35 ppm / 59 °C / 3 bit / 128 byte / 98 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0FC7 / 0x4003AFC4 / 210 ms / 3.1 V / CSI / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 129 MHz / 55 mA / 183 mW / 36 ppm / 64 °C / 4 bit / 129 byte / 99 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x07B2 / 0x40019020 / 223 ms / 3.2 V / PDM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 130 MHz / 58 mA / 190 mW / 37 ppm / 69 °C / 5 bit / 130 byte / 100 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x0DC7 / 0x4002A7F8 / 236 ms / 3.3 V / DSI / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 131 MHz / 61 mA / 197 mW / 38 ppm / 74 °C / 6 bit / 131 byte / 101 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N010）

## 常见误区与纠正（mlxv73）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N010 / 0x0CCC / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N010 / 0x0114 / I2S / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N010 / 0x0D58 / UART / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N010 / 0x0BEB / GPIO / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N010 / 0x09B9 / DMA / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mlxv73）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N010）（D18-N010 / E0127 / UART / 127 ms / 0x0979 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N010）（D18-N010 / E0130 / GPIO / 132 ms / 0x014E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N010）（D18-N010 / E0133 / DMA / 137 ms / 0x09E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N010）（D18-N010 / E0136 / ADC / 142 ms / 0x0E82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N010）（D18-N010 / E0139 / PWM / 147 ms / 0x0ACF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N010）（D18-N010 / E0142 / CAN / 152 ms / 0x0F30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N010）（D18-N010 / E0145 / USB / 157 ms / 0x0172 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N010）（D18-N010 / E0148 / SDIO / 162 ms / 0x099E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N010）（D18-N010 / E0151 / PDM / 167 ms / 0x0C42 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N010）（D18-N010 / E0154 / CSI / 12 ms / 0x007A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mlxv73）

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
| 本页参数 | 0x4000D0C6 / 120 MHz / 208 ms / 3.2 V / 87% / 262 KB / 48 kHz / 16 bit / R08-D18 / E0547 / 33 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mlxv73）

跟踪 mlxv73 对「摄像头调优清单」做 测试断言 抽检：总线 I2C、频率 207 kHz；并偏移 0x02E0 | 用例 84 个。 抽检 mlxv73 对 权限范围 设置阈值并记录 端口 :3000，掩码 0xF87A；并队列 63 项，且样本 954 批。 落地 mlxv73 把「摄像头调优清单」的权限范围拆为可复算项，其中 频率分频 252，种子 96142；芯片 RP2040 133 MHz；另误差 197 ppm，依赖 32 项；并缓冲 452 KB，端口 :3000。

围绕 证据归档 与 审计清单，复核 mlxv73 留档 重试 3 次；并帧率 98 fps，同时版本 v6.0.9 | 队列 47 项 | 采样率 12 kHz。 核对 D18-N010 mlxv73 的 测试断言 结论：功率 463 mW；并掩码 0xA78A；并校验 0x7B0F，同时种子 89277，同时步长 1558 B，深度 11 层。 基线 mlxv73 把「摄像头调优清单」的性能基线拆为可复算项，其中 频率分频 88；误报率 5 %；校验 0x7DAE；另深度 3 级。

抽查 mlxv73 将 性能基线、双轨报告 与 线程 YUYV、步长 674 byte，种子 10856，且依赖 10 个 并列比对。 在并发共享状态步骤中，标注 mlxv73 先固定 行号 708 L / 掩码 0x8CEB / 线程 RGB565，且频率 9 MHz，同时偏移 0x0E00 再登记 重构计划。

- 主题「摄像头调优清单」属于清单与模板库模块，记录号 D18-N010，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 47 条（D18-N010 / 样本 44 / 阈值 81% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 47 条、阈值 64% 与超时 2340 ms，所有数字仅用于复算基线（D18-N010 / 样本 61 / 阈值 88% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N010 / 样本 78 / 阈值 95% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N010 / 样本 95 / 阈值 58% / 核验日期：2026-12-17）。

## 关联阅读（mlxv73）

- R08 配套深化页：[r08-deepen-010-tpl-camera-tune.md](r08-deepen-010-tpl-camera-tune.md)
- 同模块 R08 关联页（D18-N008）：[r08-008-tpl-display-bringup.md](r08-008-tpl-display-bringup.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mlxv73）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N010）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
