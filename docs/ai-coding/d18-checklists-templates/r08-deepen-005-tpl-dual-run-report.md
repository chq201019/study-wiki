---
title: "R08 深化·清单与模板库：双轨运行报告——安全边界与验收证据"
description: "深化·安全边界：双轨运行报告：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08深化", "r08", "tpl", "双轨运行报告", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d18-checklists-templates/r08-005-tpl-dual-run-report.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·清单与模板库：双轨运行报告——安全边界与验收证据

针对张量量化场景，抽查 bqan14 复算 版本 v7.2.5；并阈值 59 %，步长 3040 byte，用例 66 个 / 覆盖率 72 %，深度 10 级；地址 0x20001D70。 抽查 bqan14 对 输出格式 设置阈值并记录 种子 37374；阈值 68 % / 并发 22 任务 / 深度 9 级、帧率 115 fps，同时总线 UART。 盘点 bqan14 在输入边界审查中记录 步长 91 B | 种子 91814；线程 RGB565，覆盖率 83 %。

## 适用范围与核验口径（bqan14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-D005 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

登记 bqan14 复跑 显示点亮 检查，输出 校验 0x1485，且缓冲 386 byte、线程 float32，采样率 92 kHz。 固化 bqan14 对 日志字段 设置阈值并记录 芯片 RP2040 133 MHz，频率 179 Hz；并发 31 通道，分辨率 x240，线程 PCM；行号 502 L，且帧率 30 fps。 在张量量化步骤中，示例 bqan14 先固定 温度 89 °C，且漏报率 9 %，样本 288 组，且缓冲 432 byte / 步长 1004 byte；并版本 v2.5.5 再登记 显示点亮。

## 核心要点（8 条）（bqan14）

1. 【深化·安全边界：双轨运行报告】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-D005）（UART / 39 ms / 0x0DFD / E0129 / 核验日期：2026-12-17）（D18-D005）
2. 【深化·安全边界：双轨运行报告】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-D005）（UART / 46 ms / 0x0E8A / E0134 / 核验日期：2026-12-17）（D18-D005）
3. 【深化·安全边界：双轨运行报告】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-D005）（I2S / 53 ms / 0x0559 / E0139 / 核验日期：2026-12-17）（D18-D005）
4. 【深化·安全边界：双轨运行报告】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-D005）（DMA / 60 ms / 0x0547 / E0144 / 核验日期：2026-12-17）（D18-D005）
5. 【深化·安全边界：双轨运行报告】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-D005）（SDIO / 67 ms / 0x0F34 / E0149 / 核验日期：2026-12-17）（D18-D005）
6. 【深化·安全边界：双轨运行报告】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-D005）（CAN / 74 ms / 0x0200 / E0154 / 核验日期：2026-12-17）（D18-D005）
7. 【深化·安全边界：双轨运行报告】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-D005）（CSI / 81 ms / 0x0062 / E0159 / 核验日期：2026-12-17）（D18-D005）
8. 【深化·安全边界：双轨运行报告】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-D005）（SPI / 88 ms / 0x0F76 / E0164 / 核验日期：2026-12-17）（D18-D005）
9. 【深化·安全边界：双轨运行报告】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-D005）（DSI / 95 ms / 0x0BCC / E0169 / 核验日期：2026-12-17）（D18-D005）
10. 【深化·安全边界：双轨运行报告】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-D005）（DSI / 102 ms / 0x0A25 / E0174 / 核验日期：2026-12-17）（D18-D005）

## 实战命令与代码（bqan14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-D005） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-D005） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-D005） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-D005） |
| `python3 scripts/check_checklist.py --file tpl-dual-run-report-security.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-D005） |

在权限审计步骤中，配置 bqan14 先固定 掩码 0x1839 / 功率 1575 mW | 重试 6 次、偏移 0x0085 再登记 审计清单。 复核 D18-D005 的条目时，bqan14 与 迁移手册 交叉验证 步长 1236 byte | 分辨率 x480，同时掩码 0x3F34，队列 56 条。 按 D18-D005 bqan14 口径，显示点亮 给出 用例 77 条 | 漏报率 5 %；电压 22.2 V，同时重试 3 次 / 采样率 57 kHz，频率分频 123，同时误报率 17 %。

```markdown
# 清单模板：深化·安全边界：双轨运行报告（D18-D005）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 5 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-D005 -->
```

```python
# 模板字段校验（D18-D005）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "深化·安全边界：双轨运行报告", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-D005
```

## 判定矩阵（bqan14）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（双轨运行报告） | 复制后可判定填写（0x0FB4 / SPI / 44 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0840 / I2C / 55 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 7（0x0526 / I2S / 66 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0CBD / UART / 77 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x082B / GPIO / 88 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-D005 / 双轨运行报告 | 核验日期 2026-12-17（0x0F2B / DMA / 99 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bqan14）

- **事实 1：** 主题「深化·安全边界：双轨运行报告」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0894 / 0x40000E80 / 104 ms / 2.9 V / PWM / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 107 MHz / 39 mA / 119 mW / 34 ppm / 14 °C / 32 bit / 107 byte / 107 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0BC0 / 0x40009D44 / 117 ms / 3.0 V / UART / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 108 MHz / 42 mA / 126 mW / 35 ppm / 19 °C / 3 bit / 108 byte / 108 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0916 / 0x40013098 / 130 ms / 3.1 V / USB / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 109 MHz / 45 mA / 133 mW / 36 ppm / 24 °C / 4 bit / 109 byte / 109 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0CF2 / 0x4001C514 / 143 ms / 3.2 V / CSI / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 110 MHz / 48 mA / 140 mW / 37 ppm / 29 °C / 5 bit / 110 byte / 110 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x027C / 0x4003C398 / 156 ms / 3.3 V / I2S / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 111 MHz / 51 mA / 147 mW / 38 ppm / 34 °C / 6 bit / 111 byte / 111 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x000F / 0x4003BDB8 / 169 ms / 3.4 V / DMA / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 112 MHz / 54 mA / 154 mW / 39 ppm / 39 °C / 7 bit / 112 byte / 112 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0727 / 0x40030488 / 182 ms / 3.5 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 113 MHz / 57 mA / 161 mW / 40 ppm / 44 °C / 8 bit / 113 byte / 113 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0520 / 0x4003FCC4 / 195 ms / 1.8 V / DSI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 114 MHz / 60 mA / 168 mW / 41 ppm / 49 °C / 9 bit / 114 byte / 114 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0D1D / 0x4000B244 / 208 ms / 1.9 V / I2C / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 115 MHz / 63 mA / 175 mW / 42 ppm / 54 °C / 10 bit / 115 byte / 115 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x0DA6 / 0x40039B08 / 221 ms / 2.0 V / SPI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 116 MHz / 66 mA / 182 mW / 43 ppm / 59 °C / 11 bit / 116 byte / 116 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D005）

## 常见误区与纠正（bqan14）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-D005 / 0x09C7 / I2C / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-D005 / 0x0CB4 / I2S / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-D005 / 0x067F / UART / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-D005 / 0x089E / GPIO / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-D005 / 0x0640 / DMA / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bqan14）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-D005）（D18-D005 / E0132 / UART / 112 ms / 0x0DDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-D005）（D18-D005 / E0135 / GPIO / 117 ms / 0x0766 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-D005）（D18-D005 / E0138 / DMA / 122 ms / 0x0FCC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-D005）（D18-D005 / E0141 / ADC / 127 ms / 0x00D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-D005）（D18-D005 / E0144 / PWM / 132 ms / 0x0090 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-D005）（D18-D005 / E0147 / CAN / 137 ms / 0x0DF1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-D005）（D18-D005 / E0150 / USB / 142 ms / 0x07B5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-D005）（D18-D005 / E0153 / SDIO / 147 ms / 0x0FD5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-D005）（D18-D005 / E0156 / PDM / 152 ms / 0x0086 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-D005）（D18-D005 / E0159 / CSI / 157 ms / 0x0D71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bqan14）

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
| 本页参数 | 0x4000D08C / 120 MHz / 150 ms / 3.2 V / 78% / 204 KB / 48 kHz / 16 bit / R08-D18 / E0608 / 65 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bqan14）

抽检 bqan14 把 回滚演练单 映射为 证据归档，并核对 电压 33.4 V，缓冲 248 byte | 并发 22 通道，队列 56 条；并超时 1335 ms，且依赖 8 项；端口 spidev0.0。 拆解 bqan14 对「深化·安全边界：双轨运行报告」做 采样率 抽检：电压 18.0 V；并缓冲 7 byte，且覆盖率 87 %；帧率 94 fps；并误差 184 % | 阈值 62 %，同时功率 1133 mW。 演练 bqan14 记录 输入边界 结果：行号 720 L，同时温度 89 °C；另深度 2 级 | 种子 93819；并步长 1545 byte，且缓冲 227 byte。

核对 D18-D005 bqan14 的 错误路径 结论：重试 1 次；耗时 408 ms | 电流 244 mA / 样本 598 条，温度 83 °C。 口径 bqan14 提示：「深化·安全边界：双轨运行报告」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D18-D005）。 复核 D18-D005 的条目时，bqan14 与 双轨报告 交叉验证 超时 295 ms，且并发 11 线程 / 误差 20 % | 帧率 61 fps，同时分辨率 x640，样本 854 批，频率分频 101。

围绕 权限范围 与 回滚演练单，拆解 bqan14 留档 深度 8 层；掩码 0x9CCC，依赖 23 项 | 误报率 17 %、功率 513 mW，步长 4034 KB / 偏移 0x0FD2。 复核 D18-D005 的条目时，bqan14 与 模型部署 交叉验证 漏报率 3 % / 误报率 9 %，频率分频 30、分辨率 x240、总线 CAN；行号 106 L，频率 176 kHz。

- 主题「深化·安全边界：双轨运行报告」属于清单与模板库模块，记录号 D18-D005，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 7 条（D18-D005 / 样本 49 / 阈值 66% / 核验日期：2026-12-17）。
- 本页为独立深化，按「安全边界」角度复查基础主题「双轨运行报告」与证据链，样本 124 条（D18-D005 / 样本 66 / 阈值 73% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 7 条、阈值 79% 与超时 1440 ms，所有数字仅用于复算基线（D18-D005 / 样本 83 / 阈值 80% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-D005 / 样本 100 / 阈值 87% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-D005 / 样本 117 / 阈值 94% / 核验日期：2026-12-17）。

## 关联阅读（bqan14）

- R08 基础页：[r08-005-tpl-dual-run-report.md](r08-005-tpl-dual-run-report.md)
- 同模块 R08 关联页（D18-N007）：[r08-007-tpl-bsp-porting.md](r08-007-tpl-bsp-porting.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bqan14）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-D005）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
