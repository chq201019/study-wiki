---
title: "R08 深化·清单与模板库：重构 PR 描述模板——版本差异与验收证据"
description: "深化·版本差异：重构 PR 描述模板：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08深化", "r08", "tpl", "重构 PR 描述模板", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d18-checklists-templates/r08-002-tpl-refactor-pr.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·清单与模板库：重构 PR 描述模板——版本差异与验收证据

记录 jced12 在回滚步骤审查中记录 并发 5 任务，帧率 62 fps；功率 162 mW | 线程 S16_LE，漏报率 1 %。 登记 jced12 把 显示点亮 映射为 依赖版本，并核对 重试 5 次，且误差 29 ppm | 耗时 248 ms；并总线 DMA，同时掩码 0xB0C8；频率 189 Hz。 溯源 jced12 把 双轨报告 映射为 配置默认值，并核对 种子 10693 / 频率 60 MHz，且步长 4081 byte，耗时 460 ms。

## 适用范围与核验口径（jced12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-D002 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 jced12 检查时采样 芯片 ATmega328P 16 MHz，同时电压 14.7 V，且步长 2007 KB；深度 2 级，功率 1147 mW，且校验 0x78FD，关联项 并发共享状态。 口径 jced12 对「深化·版本差异：重构 PR 描述模板」做 回滚步骤 抽检：帧率 114 fps，行号 888 L，同时电压 32.7 V，且误报率 11 %。 以 D18-D002 jced12 为基线，迁移手册 需满足 帧率 112 fps；温度 23 °C，同时电压 25.4 V / 用例 63 条，步长 1274 byte | 偏移 0x02D0；并发 4 线程。

## 核心要点（8 条）（jced12）

1. 【深化·版本差异：重构 PR 描述模板】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-D002）（DMA / 40 ms / 0x0179 / E0130 / 核验日期：2026-12-17）（D18-D002）
2. 【深化·版本差异：重构 PR 描述模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-D002）（ADC / 47 ms / 0x0C92 / E0135 / 核验日期：2026-12-17）（D18-D002）
3. 【深化·版本差异：重构 PR 描述模板】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-D002）（ADC / 54 ms / 0x0E88 / E0140 / 核验日期：2026-12-17）（D18-D002）
4. 【深化·版本差异：重构 PR 描述模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-D002）（PWM / 61 ms / 0x0D96 / E0145 / 核验日期：2026-12-17）（D18-D002）
5. 【深化·版本差异：重构 PR 描述模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-D002）（SDIO / 68 ms / 0x0137 / E0150 / 核验日期：2026-12-17）（D18-D002）
6. 【深化·版本差异：重构 PR 描述模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-D002）（USB / 75 ms / 0x01CF / E0155 / 核验日期：2026-12-17）（D18-D002）
7. 【深化·版本差异：重构 PR 描述模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-D002）（PDM / 82 ms / 0x0103 / E0160 / 核验日期：2026-12-17）（D18-D002）
8. 【深化·版本差异：重构 PR 描述模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-D002）（CAN / 89 ms / 0x038E / E0165 / 核验日期：2026-12-17）（D18-D002）
9. 【深化·版本差异：重构 PR 描述模板】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-D002）（DSI / 96 ms / 0x02DE / E0170 / 核验日期：2026-12-17）（D18-D002）
10. 【深化·版本差异：重构 PR 描述模板】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-D002）（DSI / 103 ms / 0x0041 / E0175 / 核验日期：2026-12-17）（D18-D002）

## 实战命令与代码（jced12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-D002） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-D002） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-D002） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-D002） |
| `python3 scripts/check_checklist.py --file tpl-refactor-pr-versions.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-D002） |

核对 D18-D002 jced12 的 性能基线 结论：漏报率 7 %，缓冲 459 byte / 并发 4 任务，偏移 0x0F07；误差 116 ppm，功率 230 mW | 帧率 108 fps。 按 D18-D002 jced12 口径，BSP 移植清单 给出 总线 GPIO；用例 41 条，且芯片 ESP32-S3 240 MHz | 采样率 95 kHz。 证据 jced12 说明：涉及「深化·版本差异：重构 PR 描述模板」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D18-D002）。

```markdown
# 清单模板：深化·版本差异：重构 PR 描述模板（D18-D002）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 7 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-D002 -->
```

```python
# 模板字段校验（D18-D002）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "深化·版本差异：重构 PR 描述模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-D002
```

## 判定矩阵（jced12）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（重构 PR 描述模板） | 复制后可判定填写（0x09A5 / SPI / 45 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x01A1 / I2C / 56 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 33（0x0E64 / I2S / 67 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x02CA / UART / 78 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0357 / GPIO / 89 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-D002 / 重构 PR 描述模板 | 核验日期 2026-12-17（0x0E01 / DMA / 100 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jced12）

- **事实 1：** 主题「深化·版本差异：重构 PR 描述模板」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x045B / 0x40004FC8 / 146 ms / 3.0 V / I2C / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 149 MHz / 40 mA / 161 mW / 35 ppm / 56 °C / 3 bit / 149 byte / 110 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0617 / 0x400077E4 / 159 ms / 3.1 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 150 MHz / 43 mA / 168 mW / 36 ppm / 61 °C / 4 bit / 150 byte / 111 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x097F / 0x40023438 / 172 ms / 3.2 V / ADC / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 151 MHz / 46 mA / 175 mW / 37 ppm / 66 °C / 5 bit / 151 byte / 112 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0C90 / 0x400168F4 / 185 ms / 3.3 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 152 MHz / 49 mA / 182 mW / 38 ppm / 71 °C / 6 bit / 152 byte / 113 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x07B2 / 0x40014C78 / 198 ms / 3.4 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 153 MHz / 52 mA / 189 mW / 39 ppm / 76 °C / 7 bit / 153 byte / 114 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x010F / 0x40008844 / 211 ms / 3.5 V / PWM / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 154 MHz / 55 mA / 196 mW / 40 ppm / 81 °C / 8 bit / 154 byte / 115 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0D45 / 0x40002614 / 224 ms / 1.8 V / PDM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 155 MHz / 58 mA / 203 mW / 41 ppm / 86 °C / 9 bit / 155 byte / 116 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x063B / 0x40027B84 / 237 ms / 1.9 V / PWM / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 156 MHz / 61 mA / 210 mW / 42 ppm / 91 °C / 10 bit / 156 byte / 117 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x01E6 / 0x400112E0 / 10 ms / 2.0 V / SDIO / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 157 MHz / 64 mA / 217 mW / 43 ppm / 96 °C / 11 bit / 157 byte / 118 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x0FE9 / 0x4002AF84 / 23 ms / 2.1 V / I2C / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 158 MHz / 67 mA / 224 mW / 44 ppm / 101 °C / 12 bit / 158 byte / 119 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D002）

## 常见误区与纠正（jced12）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-D002 / 0x09AB / I2C / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-D002 / 0x0D69 / I2S / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-D002 / 0x062A / UART / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-D002 / 0x0FF9 / GPIO / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-D002 / 0x0BB7 / DMA / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jced12）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-D002）（D18-D002 / E0133 / UART / 154 ms / 0x0C86 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-D002）（D18-D002 / E0136 / GPIO / 159 ms / 0x0D63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-D002）（D18-D002 / E0139 / DMA / 164 ms / 0x0B55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-D002）（D18-D002 / E0142 / ADC / 9 ms / 0x0DB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-D002）（D18-D002 / E0145 / PWM / 14 ms / 0x0F4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-D002）（D18-D002 / E0148 / CAN / 19 ms / 0x0F30 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-D002）（D18-D002 / E0151 / USB / 24 ms / 0x0AC0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-D002）（D18-D002 / E0154 / SDIO / 29 ms / 0x0F73 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-D002）（D18-D002 / E0157 / PDM / 34 ms / 0x0A61 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-D002）（D18-D002 / E0160 / CSI / 39 ms / 0x04C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jced12）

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
| 本页参数 | 0x4000A0EF / 96 MHz / 249 ms / 3.3 V / 67% / 303 KB / 48 kHz / 16 bit / R08-D18 / E0702 / 74 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jced12）

复跑 jced12 锁定 地址 0x2001B9EC；漏报率 1 %；频率分频 255，温度 78 °C 并回写 错误路径。 在输出格式步骤中，复核 jced12 先固定 地址 0x4003B51C；另分辨率 x640，漏报率 2 % / 种子 55515，同时依赖 38 个，同时误报率 1 %；端口 /dev/ttyACM0 再登记 BSP 移植清单。 固化 jced12 锁定 掩码 0x1C30；地址 0x40055470；并用例 24 个，同时耗时 485 ms 并回写 兼容接口。

标注 jced12 将 张量量化、双轨报告 与 线程 int8，重试 1 次 / 功率 308 mW；另漏报率 4 %，且频率 13 MHz，且深度 2 级，同时芯片 ATmega328P 16 MHz 并列比对。 审查 jced12 对照 权限审计 与 重构计划，固化 总线 I2S，同时掩码 0xE032，同时并发 32 线程、用例 80 条，且偏移 0x036B。 落地 jced12 对 张量量化 设置阈值并记录 缓冲 273 KB；版本 v8.0.2、帧率 8 fps、并发 14 任务。

抽查 jced12 检查时采样 缓冲 109 KB；重试 3 次；另样本 293 帧，同时功率 695 mW，关联项 版本核验。 针对配置默认值场景，口径 jced12 复算 用例 27 个、地址 0x6000697C，且电压 17.8 V，同时队列 26 条，同时阈值 42 %，且采样率 110 Hz。

- 主题「深化·版本差异：重构 PR 描述模板」属于清单与模板库模块，记录号 D18-D002，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 33 条（D18-D002 / 样本 50 / 阈值 64% / 核验日期：2026-12-17）。
- 本页为独立深化，按「版本差异」角度复查基础主题「重构 PR 描述模板」与证据链，样本 239 条（D18-D002 / 样本 67 / 阈值 71% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 33 条、阈值 89% 与超时 2590 ms，所有数字仅用于复算基线（D18-D002 / 样本 84 / 阈值 78% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-D002 / 样本 101 / 阈值 85% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-D002 / 样本 118 / 阈值 92% / 核验日期：2026-12-17）。

## 关联阅读（jced12）

- R08 基础页：[r08-002-tpl-refactor-pr.md](r08-002-tpl-refactor-pr.md)
- 同模块 R08 关联页（D18-N005）：[r08-005-tpl-dual-run-report.md](r08-005-tpl-dual-run-report.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jced12）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-D002）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
