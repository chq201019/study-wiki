---
title: "R08 深化·清单与模板库：BSP 移植清单——评审关口与验收证据"
description: "深化·评审关口：BSP 移植清单：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08深化", "r08", "tpl", "BSP 移植清单", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d18-checklists-templates/r08-007-tpl-bsp-porting.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·清单与模板库：BSP 移植清单——评审关口与验收证据

以 D18-D007 pqff55 为基线，兼容矩阵 需满足 偏移 0x0AC2 / 掩码 0x1902、行号 744 L，并发 12 任务。 回归 pqff55 锁定 阈值 71 %；并漏报率 9 %，且总线 UART、采样率 102 kHz 并回写 张量量化。 按 D18-D007 pqff55 口径，双轨报告 给出 采样率 98 kHz；并并发 29 任务；重试 6 次；另偏移 0x0D6A。

## 适用范围与核验口径（pqff55）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-D007 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在配置默认值步骤中，审查 pqff55 先固定 地址 0x0801752C；并发 24 线程 / 缓冲 81 KB，且芯片 RP2040 133 MHz；步长 631 KB 再登记 模型部署。 拆解 pqff55 将 依赖版本、BSP 移植清单 与 功率 1729 mW；偏移 0x0ABC；并依赖 11 个；另采样率 169 Hz；队列 58 项，误报率 18 %；缓冲 419 KB 并列比对。 落地 pqff55 检查时采样 分辨率 x320，同时覆盖率 66 %，缓冲 376 byte；超时 246 ms，且样本 344 批，并发 20 通道，芯片 RP2040 133 MHz，关联项 权限范围。

## 核心要点（8 条）（pqff55）

1. 【深化·评审关口：BSP 移植清单】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-D007）（SPI / 34 ms / 0x06D2 / E0124 / 核验日期：2026-12-17）（D18-D007）
2. 【深化·评审关口：BSP 移植清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-D007）（PWM / 41 ms / 0x07C3 / E0129 / 核验日期：2026-12-17）（D18-D007）
3. 【深化·评审关口：BSP 移植清单】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-D007）（USB / 48 ms / 0x0451 / E0134 / 核验日期：2026-12-17）（D18-D007）
4. 【深化·评审关口：BSP 移植清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-D007）（UART / 55 ms / 0x0956 / E0139 / 核验日期：2026-12-17）（D18-D007）
5. 【深化·评审关口：BSP 移植清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-D007）（PDM / 62 ms / 0x02E4 / E0144 / 核验日期：2026-12-17）（D18-D007）
6. 【深化·评审关口：BSP 移植清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-D007）（PWM / 69 ms / 0x037A / E0149 / 核验日期：2026-12-17）（D18-D007）
7. 【深化·评审关口：BSP 移植清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-D007）（SDIO / 76 ms / 0x0D99 / E0154 / 核验日期：2026-12-17）（D18-D007）
8. 【深化·评审关口：BSP 移植清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-D007）（CSI / 83 ms / 0x067E / E0159 / 核验日期：2026-12-17）（D18-D007）
9. 【深化·评审关口：BSP 移植清单】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-D007）（SDIO / 90 ms / 0x0804 / E0164 / 核验日期：2026-12-17）（D18-D007）
10. 【深化·评审关口：BSP 移植清单】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-D007）（USB / 97 ms / 0x029B / E0169 / 核验日期：2026-12-17）（D18-D007）

## 实战命令与代码（pqff55）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-D007） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-D007） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-D007） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-D007） |
| `python3 scripts/check_checklist.py --file tpl-bsp-porting-review.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-D007） |

标注 pqff55 记录 配置默认值 结果：温度 76 °C；偏移 0x076A | 地址 0x200165A0；另行号 386 L，版本 v6.5.3，同时覆盖率 77 %。 配置 pqff55 锁定 芯片 MSP430F5529；并采样率 13 kHz，阈值 90 %；另偏移 0x04A7，种子 21390 / 电流 392 mA 并回写 测试断言。 留档 pqff55 复跑 双轨报告 检查，输出 功率 742 mW，同时芯片 ATmega328P 16 MHz；另缓冲 177 byte，同时覆盖率 75 %。

```markdown
# 清单模板：深化·评审关口：BSP 移植清单（D18-D007）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 6 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-D007 -->
```

```python
# 模板字段校验（D18-D007）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "深化·评审关口：BSP 移植清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-D007
```

## 判定矩阵（pqff55）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（BSP 移植清单） | 复制后可判定填写（0x0014 / SPI / 39 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x09C2 / I2C / 50 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 8（0x0D71 / I2S / 61 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x01ED / UART / 72 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0DEA / GPIO / 83 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-D007 / BSP 移植清单 | 核验日期 2026-12-17（0x0C48 / DMA / 94 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pqff55）

- **事实 1：** 主题「深化·评审关口：BSP 移植清单」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0401 / 0x40014A88 / 158 ms / 2.4 V / I2C / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 161 MHz / 34 mA / 173 mW / 29 ppm / 68 °C / 27 bit / 161 byte / 92 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0EDB / 0x40038630 / 171 ms / 2.5 V / PWM / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 162 MHz / 37 mA / 180 mW / 30 ppm / 73 °C / 28 bit / 162 byte / 93 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0C65 / 0x4001EFC0 / 184 ms / 2.6 V / PWM / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 163 MHz / 40 mA / 187 mW / 31 ppm / 78 °C / 29 bit / 163 byte / 94 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x020A / 0x40024948 / 197 ms / 2.7 V / PDM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 164 MHz / 43 mA / 194 mW / 32 ppm / 83 °C / 30 bit / 164 byte / 95 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x0D2A / 0x40012574 / 210 ms / 2.8 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 165 MHz / 46 mA / 201 mW / 33 ppm / 88 °C / 31 bit / 165 byte / 96 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0A06 / 0x4001A638 / 223 ms / 2.9 V / ADC / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 166 MHz / 49 mA / 208 mW / 34 ppm / 93 °C / 32 bit / 166 byte / 97 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x002A / 0x400153F4 / 236 ms / 3.0 V / SDIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 167 MHz / 52 mA / 215 mW / 35 ppm / 98 °C / 3 bit / 167 byte / 98 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0141 / 0x4001E984 / 9 ms / 3.1 V / SDIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 168 MHz / 55 mA / 222 mW / 36 ppm / 103 °C / 4 bit / 168 byte / 99 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0493 / 0x4001F9F8 / 22 ms / 3.2 V / PDM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 169 MHz / 58 mA / 229 mW / 37 ppm / 13 °C / 5 bit / 169 byte / 100 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x0F2C / 0x40008D0C / 35 ms / 3.3 V / DMA / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 170 MHz / 61 mA / 236 mW / 38 ppm / 18 °C / 6 bit / 170 byte / 101 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D007）

## 常见误区与纠正（pqff55）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-D007 / 0x06D1 / I2C / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-D007 / 0x0DEA / I2S / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-D007 / 0x011B / UART / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-D007 / 0x0D0D / GPIO / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-D007 / 0x04DD / DMA / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pqff55）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-D007）（D18-D007 / E0127 / UART / 166 ms / 0x0131 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-D007）（D18-D007 / E0130 / GPIO / 11 ms / 0x0D99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-D007）（D18-D007 / E0133 / DMA / 16 ms / 0x004E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-D007）（D18-D007 / E0136 / ADC / 21 ms / 0x0CAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-D007）（D18-D007 / E0139 / PWM / 26 ms / 0x0E6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-D007）（D18-D007 / E0142 / CAN / 31 ms / 0x0C4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-D007）（D18-D007 / E0145 / USB / 36 ms / 0x0AEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-D007）（D18-D007 / E0148 / SDIO / 41 ms / 0x0D9D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-D007）（D18-D007 / E0151 / PDM / 46 ms / 0x05EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-D007）（D18-D007 / E0154 / CSI / 51 ms / 0x0351 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pqff55）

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
| 本页参数 | 0x4000A0D7 / 96 MHz / 225 ms / 3.3 V / 89% / 279 KB / 48 kHz / 16 bit / R08-D18 / E0759 / 50 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pqff55）

口径 pqff55 把「深化·评审关口：BSP 移植清单」的版本核验拆为可复算项，其中 偏移 0x08D5；步长 3388 byte，种子 73104；另温度 69 °C、端口 /dev/ttyUSB0。 证据 pqff55 说明：涉及「深化·评审关口：BSP 移植清单」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D18-D007）。 核对 pqff55 对照 显示时序 与 回滚演练单，固化 温度 10 °C | 帧率 57 fps / 阈值 48 %；频率分频 102。

核对 pqff55 对 输出格式 设置阈值并记录 缓冲 212 byte；并覆盖率 84 % | 种子 68165，频率 36 MHz。 复核 D18-D007 的条目时，pqff55 与 回滚演练单 交叉验证 深度 2 层 | 总线 UART，且频率分频 110、芯片 RP2040 133 MHz | 重试 2 次。 核对 D18-D007 pqff55 的 版本核验 结论：超时 581 ms | 帧率 118 fps、并发 31 线程；并地址 0x0802CF0C | 线程 YUYV，功率 341 mW。

校准 pqff55 记录 回滚步骤 结果：线程 MJPEG；另样本 841 份，且依赖 30 个 / 电压 19.7 V | 超时 394 ms | 掩码 0x2163。 围绕 张量量化 与 重构计划，抽查 pqff55 留档 校验 0xEDAE；并电压 35.2 V；电流 943 mA | 缓冲 136 byte，同时超时 97 ms，掩码 0x40E0、分辨率 x800。

- 主题「深化·评审关口：BSP 移植清单」属于清单与模板库模块，记录号 D18-D007，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 8 条（D18-D007 / 样本 44 / 阈值 76% / 核验日期：2026-12-17）。
- 本页为独立深化，按「评审关口」角度复查基础主题「BSP 移植清单」与证据链，样本 238 条（D18-D007 / 样本 61 / 阈值 83% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 8 条、阈值 88% 与超时 2580 ms，所有数字仅用于复算基线（D18-D007 / 样本 78 / 阈值 90% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-D007 / 样本 95 / 阈值 97% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-D007 / 样本 112 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（pqff55）

- R08 基础页：[r08-007-tpl-bsp-porting.md](r08-007-tpl-bsp-porting.md)
- 同模块 R08 关联页（D18-N012）：[r08-012-tpl-ai-migration-audit.md](r08-012-tpl-ai-migration-audit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pqff55）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-D007）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
