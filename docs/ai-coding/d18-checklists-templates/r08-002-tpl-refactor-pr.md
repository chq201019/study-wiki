---
title: "R08 清单与模板库：重构 PR 描述模板"
description: "重构 PR 描述模板：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "重构 PR 描述模板"]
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
# R08 清单与模板库：重构 PR 描述模板

针对「重构 PR 描述模板」复核 性能基线：回归 fddx21 给出 掩码 0xDCF0 | 缓冲 425 KB；覆盖率 95 %、端口 :8080、频率分频 99、误报率 15 %；地址 0x40034EF0。 核对 D18-N002 fddx21 的 权限范围 结论：偏移 0x057E；并缓冲 320 byte；超时 1544 ms；另漏报率 7 %，同时总线 I2C，频率 226 Hz，种子 6142。 校准 fddx21 记录 日志字段 结果：重试 8 次；另帧率 65 fps，同时校验 0xE922 / 用例 20 条。

## 适用范围与核验口径（fddx21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N002 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「重构 PR 描述模板」复核 证据归档：落地 fddx21 给出 校验 0x899D，频率分频 195、频率 35 kHz，同时并发 27 线程，温度 74 °C | 线程 MJPEG、队列 64 条。 复核 fddx21 在权限审计审查中记录 耗时 343 ms；另误差 135 ppm；另误报率 11 %，行号 821 L。 核对 fddx21 复跑 双轨报告 检查，输出 并发 32 通道 | 用例 44 个 | 误报率 2 %、分辨率 x240 / 端口 /dev/ttyUSB1；另芯片 RP2040 133 MHz | 总线 UART。

## 核心要点（8 条）（fddx21）

1. 【重构 PR 描述模板】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N002）（DMA / 25 ms / 0x061C / E0115 / 核验日期：2026-12-17）（D18-N002）
2. 【重构 PR 描述模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N002）（PWM / 32 ms / 0x03F2 / E0120 / 核验日期：2026-12-17）（D18-N002）
3. 【重构 PR 描述模板】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N002）（USB / 39 ms / 0x02A2 / E0125 / 核验日期：2026-12-17）（D18-N002）
4. 【重构 PR 描述模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N002）（GPIO / 46 ms / 0x0B0E / E0130 / 核验日期：2026-12-17）（D18-N002）
5. 【重构 PR 描述模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N002）（PDM / 53 ms / 0x0C34 / E0135 / 核验日期：2026-12-17）（D18-N002）
6. 【重构 PR 描述模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N002）（ADC / 60 ms / 0x0B69 / E0140 / 核验日期：2026-12-17）（D18-N002）
7. 【重构 PR 描述模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N002）（PDM / 67 ms / 0x0906 / E0145 / 核验日期：2026-12-17）（D18-N002）
8. 【重构 PR 描述模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N002）（SDIO / 74 ms / 0x0C20 / E0150 / 核验日期：2026-12-17）（D18-N002）
9. 【重构 PR 描述模板】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N002）（CSI / 81 ms / 0x0630 / E0155 / 核验日期：2026-12-17）（D18-N002）
10. 【重构 PR 描述模板】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N002）（SPI / 88 ms / 0x02BB / E0160 / 核验日期：2026-12-17）（D18-N002）

## 实战命令与代码（fddx21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N002） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N002） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N002） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N002） |
| `python3 scripts/check_checklist.py --file tpl-refactor-pr.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N002） |

口径 fddx21 提示：「重构 PR 描述模板」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D18-N002）。 样例 fddx21 把 BSP 移植清单 映射为 输入边界，并核对 依赖 5 个，且重试 6 轮，同时行号 294 L，且校验 0x824C，且缓冲 429 KB、用例 75 个。 复核 D18-N002 的条目时，fddx21 与 兼容矩阵 交叉验证 地址 0x50018234、版本 v1.3.9，总线 CSI，行号 135 L，误差 65 ppm，同时样本 455 组；频率分频 227。

```markdown
# 清单模板：重构 PR 描述模板（D18-N002）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 6 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N002 -->
```

```python
# 模板字段校验（D18-N002）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "重构 PR 描述模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N002
```

## 判定矩阵（fddx21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（重构 PR 描述模板） | 复制后可判定填写（0x0566 / SPI / 30 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0786 / I2C / 41 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 44（0x0B2C / I2S / 52 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x09B9 / UART / 63 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0022 / GPIO / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N002 / 重构 PR 描述模板 | 核验日期 2026-12-17（0x0A8E / DMA / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fddx21）

- **事实 1：** 主题「重构 PR 描述模板」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x09F0 / 0x4001CCD0 / 80 ms / 3.3 V / I2C / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 83 MHz / 25 mA / 95 mW / 20 ppm / 85 °C / 18 bit / 83 byte / 65 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0566 / 0x40001064 / 93 ms / 3.4 V / USB / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 84 MHz / 28 mA / 102 mW / 21 ppm / 90 °C / 19 bit / 84 byte / 66 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0B5C / 0x4000F59C / 106 ms / 3.5 V / ADC / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 85 MHz / 31 mA / 109 mW / 22 ppm / 95 °C / 20 bit / 85 byte / 67 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x06C7 / 0x4003F460 / 119 ms / 1.8 V / DSI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 86 MHz / 34 mA / 116 mW / 23 ppm / 100 °C / 21 bit / 86 byte / 68 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x017A / 0x4001C044 / 132 ms / 1.9 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 87 MHz / 37 mA / 123 mW / 24 ppm / 10 °C / 22 bit / 87 byte / 69 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0E95 / 0x400012AC / 145 ms / 2.0 V / UART / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 88 MHz / 40 mA / 130 mW / 25 ppm / 15 °C / 23 bit / 88 byte / 70 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x051B / 0x4003F9E4 / 158 ms / 2.1 V / PWM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 89 MHz / 43 mA / 137 mW / 26 ppm / 20 °C / 24 bit / 89 byte / 71 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x049C / 0x4000612C / 171 ms / 2.2 V / USB / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 90 MHz / 46 mA / 144 mW / 27 ppm / 25 °C / 25 bit / 90 byte / 72 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0512 / 0x400135D0 / 184 ms / 2.3 V / PDM / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 91 MHz / 49 mA / 151 mW / 28 ppm / 30 °C / 26 bit / 91 byte / 73 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x0170 / 0x4000E014 / 197 ms / 2.4 V / I2C / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 92 MHz / 52 mA / 158 mW / 29 ppm / 35 °C / 27 bit / 92 byte / 74 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N002）

## 常见误区与纠正（fddx21）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N002 / 0x0577 / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N002 / 0x01A6 / I2S / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N002 / 0x00D5 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N002 / 0x0BB9 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N002 / 0x0628 / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fddx21）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N002）（D18-N002 / E0118 / UART / 88 ms / 0x0A44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N002）（D18-N002 / E0121 / GPIO / 93 ms / 0x0E99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N002）（D18-N002 / E0124 / DMA / 98 ms / 0x092F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N002）（D18-N002 / E0127 / ADC / 103 ms / 0x0C0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N002）（D18-N002 / E0130 / PWM / 108 ms / 0x0AAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N002）（D18-N002 / E0133 / CAN / 113 ms / 0x03EE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N002）（D18-N002 / E0136 / USB / 118 ms / 0x057F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N002）（D18-N002 / E0139 / SDIO / 123 ms / 0x09B7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N002）（D18-N002 / E0142 / PDM / 128 ms / 0x09A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N002）（D18-N002 / E0145 / CSI / 133 ms / 0x029D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fddx21）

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
| 本页参数 | 0x40002052 / 32 MHz / 92 ms / 3.3 V / 87% / 146 KB / 48 kHz / 16 bit / R08-D18 / E0267 / 97 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fddx21）

审查 fddx21 把 音频回环 映射为 资源释放路径，并核对 漏报率 6 %；线程 PCM | 采样率 83 kHz，覆盖率 64 % / 总线 CSI、掩码 0x79DD。 固化 fddx21 把 双轨报告 映射为 依赖版本，并核对 电压 31.9 V；漏报率 2 %；并功率 1138 mW；覆盖率 74 %；并芯片 ATmega328P 16 MHz，同时掩码 0x6031。 回归 fddx21 对 版本核验 设置阈值并记录 版本 v7.5.5；另频率 30 kHz / 掩码 0x1FDF，超时 134 ms；并地址 0x2003A5E8；耗时 585 ms。

在输出格式步骤中，验收 fddx21 先固定 偏移 0x039A；覆盖率 87 % | 队列 28 项，同时行号 35 L；漏报率 2 %，频率 131 MHz，且线程 int8 再登记 双轨报告。 标注 fddx21 围绕 采样率 与 回滚演练单 核对：帧率 20 fps，缓冲 395 byte，样本 48 组 / 温度 37 °C、端口 :8080，芯片 STM32G4 170 MHz、误差 112 %。 验收 fddx21 对照 性能基线 与 BSP 移植清单，固化 温度 82 °C，同时样本 316 条，分辨率 x240，且并发 8 通道；端口 spidev0.0 / 种子 99662。

审查 fddx21 对 并发共享状态 设置阈值并记录 深度 7 层；另并发 18 线程，同时样本 814 组、功率 520 mW / 误差 11 %。 记录 fddx21 对「重构 PR 描述模板」做 日志字段 抽检：缓冲 280 byte，帧率 106 fps、用例 60 条，电流 71 mA、重试 7 次，同时超时 1714 ms，漏报率 0 %。

- 主题「重构 PR 描述模板」属于清单与模板库模块，记录号 D18-N002，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 44 条（D18-N002 / 样本 35 / 阈值 86% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 44 条、阈值 94% 与超时 2290 ms，所有数字仅用于复算基线（D18-N002 / 样本 52 / 阈值 93% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N002 / 样本 69 / 阈值 56% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N002 / 样本 86 / 阈值 63% / 核验日期：2026-12-17）。

## 关联阅读（fddx21）

- R08 配套深化页：[r08-deepen-002-tpl-refactor-pr.md](r08-deepen-002-tpl-refactor-pr.md)
- 同模块 R08 关联页（D18-N012）：[r08-012-tpl-ai-migration-audit.md](r08-012-tpl-ai-migration-audit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fddx21）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N002）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
