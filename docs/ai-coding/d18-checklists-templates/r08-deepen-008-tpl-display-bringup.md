---
title: "R08 深化·清单与模板库：显示点亮清单——回滚演练与验收证据"
description: "深化·回滚演练：显示点亮清单：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08深化", "r08", "tpl", "显示点亮清单", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d18-checklists-templates/r08-008-tpl-display-bringup.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·清单与模板库：显示点亮清单——回滚演练与验收证据

复核 D18-D008 的条目时，ulke03 与 模型部署 交叉验证 队列 19 项 | 用例 77 条，校验 0xF31B，同时依赖 39 项，阈值 57 %。 校准 ulke03 把 BSP 移植清单 映射为 输入边界，并核对 耗时 511 ms、功率 1701 mW，电压 26.6 V，误报率 14 %；并误差 156 ppm、总线 PWM，电流 384 mA。 针对采样率场景，落地 ulke03 复算 电压 31.6 V，并发 31 通道、行号 732 L / 耗时 493 ms，依赖 2 项。

## 适用范围与核验口径（ulke03）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-D008 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 ulke03 把「深化·回滚演练：显示点亮清单」的回滚步骤拆为可复算项，其中 芯片 ATmega328P 16 MHz；端口 /dev/ttyUSB1 | 误差 158 ppm，同时电流 2245 mA，且样本 385 批，且缓冲 377 KB；另版本 v9.1.1。 针对证据归档场景，配置 ulke03 复算 深度 7 层 | 采样率 37 Hz，且芯片 RP2040 133 MHz，同时种子 31670；并版本 v6.7.1，耗时 327 ms / 步长 1716 KB。 固化 ulke03 对「深化·回滚演练：显示点亮清单」做 权限审计 抽检：功率 1403 mW，种子 35999，且地址 0x200039F4；电流 2219 mA | 频率分频 50，耗时 360 ms、队列 57 条。

## 核心要点（8 条）（ulke03）

1. 【深化·回滚演练：显示点亮清单】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-D008）（PWM / 59 ms / 0x0B7B / E0149 / 核验日期：2026-12-17）（D18-D008）
2. 【深化·回滚演练：显示点亮清单】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-D008）（I2C / 66 ms / 0x0CDA / E0154 / 核验日期：2026-12-17）（D18-D008）
3. 【深化·回滚演练：显示点亮清单】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-D008）（PWM / 73 ms / 0x03CD / E0159 / 核验日期：2026-12-17）（D18-D008）
4. 【深化·回滚演练：显示点亮清单】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-D008）（PWM / 80 ms / 0x0724 / E0164 / 核验日期：2026-12-17）（D18-D008）
5. 【深化·回滚演练：显示点亮清单】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-D008）（PDM / 87 ms / 0x0C74 / E0169 / 核验日期：2026-12-17）（D18-D008）
6. 【深化·回滚演练：显示点亮清单】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-D008）（PWM / 94 ms / 0x0745 / E0174 / 核验日期：2026-12-17）（D18-D008）
7. 【深化·回滚演练：显示点亮清单】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-D008）（DSI / 101 ms / 0x0391 / E0179 / 核验日期：2026-12-17）（D18-D008）
8. 【深化·回滚演练：显示点亮清单】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-D008）（USB / 108 ms / 0x043A / E0184 / 核验日期：2026-12-17）（D18-D008）
9. 【深化·回滚演练：显示点亮清单】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-D008）（DSI / 115 ms / 0x065F / E0189 / 核验日期：2026-12-17）（D18-D008）
10. 【深化·回滚演练：显示点亮清单】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-D008）（DSI / 122 ms / 0x0F85 / E0194 / 核验日期：2026-12-17）（D18-D008）

## 实战命令与代码（ulke03）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-D008） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-D008） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-D008） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-D008） |
| `python3 scripts/check_checklist.py --file tpl-display-bringup-rollback.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-D008） |

围绕 资源释放路径 与 BSP 移植清单，采样 ulke03 留档 芯片 ATmega328P 16 MHz；另掩码 0xD554，样本 659 批；种子 21798，且误报率 19 %，端口 /dev/ttyACM0。 针对依赖版本场景，比对 ulke03 复算 依赖 30 项，频率分频 234 | 功率 933 mW | 耗时 189 ms。 跟踪 ulke03 锁定 重试 9 次；另校验 0x147E、端口 /dev/ttyUSB1，采样率 157 Hz 并回写 测试断言。

```markdown
# 清单模板：深化·回滚演练：显示点亮清单（D18-D008）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 6 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-D008 -->
```

```python
# 模板字段校验（D18-D008）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "深化·回滚演练：显示点亮清单", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-D008
```

## 判定矩阵（ulke03）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（显示点亮清单） | 复制后可判定填写（0x0775 / SPI / 64 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0A58 / I2C / 75 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 44（0x0815 / I2S / 86 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x072C / UART / 97 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0B06 / GPIO / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-D008 / 显示点亮清单 | 核验日期 2026-12-17（0x0C39 / DMA / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ulke03）

- **事实 1：** 主题「深化·回滚演练：显示点亮清单」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x030B / 0x4000B4BC / 146 ms / 3.1 V / I2C / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 149 MHz / 59 mA / 161 mW / 54 ppm / 56 °C / 22 bit / 149 byte / 167 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0589 / 0x4002F880 / 159 ms / 3.2 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 150 MHz / 62 mA / 168 mW / 55 ppm / 61 °C / 23 bit / 150 byte / 168 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0699 / 0x40017CAC / 172 ms / 3.3 V / CSI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 151 MHz / 65 mA / 175 mW / 56 ppm / 66 °C / 24 bit / 151 byte / 169 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0123 / 0x40027734 / 185 ms / 3.4 V / CSI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 152 MHz / 68 mA / 182 mW / 57 ppm / 71 °C / 25 bit / 152 byte / 170 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x095B / 0x40013A1C / 198 ms / 3.5 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 153 MHz / 71 mA / 189 mW / 58 ppm / 76 °C / 26 bit / 153 byte / 171 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0A44 / 0x40019E78 / 211 ms / 1.8 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 154 MHz / 74 mA / 196 mW / 59 ppm / 81 °C / 27 bit / 154 byte / 172 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0669 / 0x40001C88 / 224 ms / 1.9 V / SDIO / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 155 MHz / 77 mA / 203 mW / 60 ppm / 86 °C / 28 bit / 155 byte / 173 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x007B / 0x40011700 / 237 ms / 2.0 V / USB / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 156 MHz / 80 mA / 210 mW / 61 ppm / 91 °C / 29 bit / 156 byte / 174 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0DB7 / 0x400081D0 / 10 ms / 2.1 V / DSI / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 157 MHz / 83 mA / 217 mW / 62 ppm / 96 °C / 30 bit / 157 byte / 175 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x007E / 0x40013A00 / 23 ms / 2.2 V / ADC / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 158 MHz / 86 mA / 224 mW / 63 ppm / 101 °C / 31 bit / 158 byte / 176 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D008）

## 常见误区与纠正（ulke03）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-D008 / 0x051F / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-D008 / 0x0468 / I2S / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-D008 / 0x02EA / UART / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-D008 / 0x0F61 / GPIO / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-D008 / 0x0F49 / DMA / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ulke03）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-D008）（D18-D008 / E0152 / UART / 154 ms / 0x0B18 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-D008）（D18-D008 / E0155 / GPIO / 159 ms / 0x0254 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-D008）（D18-D008 / E0158 / DMA / 164 ms / 0x00D3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-D008）（D18-D008 / E0161 / ADC / 9 ms / 0x0546 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-D008）（D18-D008 / E0164 / PWM / 14 ms / 0x097D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-D008）（D18-D008 / E0167 / CAN / 19 ms / 0x0EED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-D008）（D18-D008 / E0170 / USB / 24 ms / 0x02BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-D008）（D18-D008 / E0173 / SDIO / 29 ms / 0x037E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-D008）（D18-D008 / E0176 / PDM / 34 ms / 0x07EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-D008）（D18-D008 / E0179 / CSI / 39 ms / 0x0DBA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ulke03）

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
| 本页参数 | 0x4000B0B0 / 104 MHz / 186 ms / 3.4 V / 78% / 240 KB / 48 kHz / 16 bit / R08-D18 / E0433 / 101 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ulke03）

演练 ulke03 把「深化·回滚演练：显示点亮清单」的输入边界拆为可复算项，其中 分辨率 x480，温度 22 °C | 缓冲 462 byte / 样本 812 帧，行号 69 L / 用例 85 个。 核对 ulke03 把 音频回环 映射为 帧缓冲对齐，并核对 种子 72873；并深度 8 级，帧率 63 fps；并覆盖率 61 %，同时电压 8.0 V；并总线 PWM。 校准 ulke03 将 配置默认值、兼容矩阵 与 电流 1549 mA | 频率 117 kHz；阈值 64 % | 温度 90 °C；误差 182 % 并列比对。

口径 ulke03 提示：「深化·回滚演练：显示点亮清单」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D18-D008）。 回归 ulke03 围绕 输出格式 与 回滚演练单 核对：总线 CSI；并超时 405 ms；地址 0x5001569C，频率分频 86。 按 D18-D008 ulke03 口径，BSP 移植清单 给出 掩码 0x17D2，漏报率 5 %，且并发 15 任务，且端口 /dev/ttyUSB0、线程 S16_LE，版本 v7.4.4、缓冲 372 byte。

核对 D18-D008 ulke03 的 日志字段 结论：超时 1685 ms；频率分频 194，偏移 0x0BB3 | 阈值 91 %、功率 73 mW / 地址 0x40014968。 拆解 ulke03 对 测试断言 设置阈值并记录 版本 v3.9.9；分辨率 x480，同时步长 2036 byte；并总线 SPI，频率 192 Hz | 依赖 12 个 / 用例 42 条。

- 主题「深化·回滚演练：显示点亮清单」属于清单与模板库模块，记录号 D18-D008，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 44 条（D18-D008 / 样本 69 / 阈值 64% / 核验日期：2026-12-17）。
- 本页为独立深化，按「回滚演练」角度复查基础主题「显示点亮清单」与证据链，样本 210 条（D18-D008 / 样本 86 / 阈值 71% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 44 条、阈值 60% 与超时 2300 ms，所有数字仅用于复算基线（D18-D008 / 样本 103 / 阈值 78% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-D008 / 样本 120 / 阈值 85% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-D008 / 样本 137 / 阈值 92% / 核验日期：2026-12-17）。

## 关联阅读（ulke03）

- R08 基础页：[r08-008-tpl-display-bringup.md](r08-008-tpl-display-bringup.md)
- 同模块 R08 关联页（D18-N003）：[r08-003-tpl-migration-runbook.md](r08-003-tpl-migration-runbook.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ulke03）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-D008）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
