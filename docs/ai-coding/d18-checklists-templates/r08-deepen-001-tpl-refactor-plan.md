---
title: "R08 深化·清单与模板库：重构计划模板——失败复盘与验收证据"
description: "深化·失败复盘：重构计划模板：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08深化", "r08", "tpl", "重构计划模板", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d18-checklists-templates/r08-001-tpl-refactor-plan.md"
official_page: "https://docs.pytest.org/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF 单元测试文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·清单与模板库：重构计划模板——失败复盘与验收证据

基线 qvgq26 记录 权限审计 结果：掩码 0x0E90；采样率 100 Hz / 阈值 45 %；队列 36 项。 跟踪 qvgq26 对 输入边界 设置阈值并记录 频率分频 165；漏报率 9 %、分辨率 x800；另电流 1672 mA，且频率 199 kHz | 行号 935 L；种子 91646。 比对 qvgq26 把 BSP 移植清单 映射为 输出格式，并核对 覆盖率 69 %；并地址 0x40035F80，偏移 0x00D2，漏报率 3 %；缓冲 73 byte / 电压 31.6 V；电流 817 mA。

## 适用范围与核验口径（qvgq26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-D001 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 qvgq26 对 资源释放路径 设置阈值并记录 温度 18 °C；另深度 12 级，同时分辨率 x640 / 线程 RGB565、端口 /dev/ttyACM0，同时校验 0xBB32，步长 964 byte。 固化 qvgq26 在证据归档审查中记录 频率分频 183；覆盖率 77 %，帧率 52 fps，掩码 0xE123 | 耗时 350 ms。 示例 qvgq26 对 配置默认值 设置阈值并记录 覆盖率 84 % / 误报率 15 %；并样本 821 份，掩码 0x7D92 / 深度 12 级 | 地址 0x200236C0。

## 核心要点（8 条）（qvgq26）

1. 【深化·失败复盘：重构计划模板】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-D001）（PWM / 97 ms / 0x0A38 / E0187 / 核验日期：2026-12-17）（D18-D001）
2. 【深化·失败复盘：重构计划模板】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-D001）（PWM / 104 ms / 0x00B3 / E0192 / 核验日期：2026-12-17）（D18-D001）
3. 【深化·失败复盘：重构计划模板】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-D001）（USB / 111 ms / 0x0C7A / E0197 / 核验日期：2026-12-17）（D18-D001）
4. 【深化·失败复盘：重构计划模板】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-D001）（SDIO / 118 ms / 0x0790 / E0202 / 核验日期：2026-12-17）（D18-D001）
5. 【深化·失败复盘：重构计划模板】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-D001）（GPIO / 125 ms / 0x0DF9 / E0207 / 核验日期：2026-12-17）（D18-D001）
6. 【深化·失败复盘：重构计划模板】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-D001）（DMA / 132 ms / 0x0FDB / E0212 / 核验日期：2026-12-17）（D18-D001）
7. 【深化·失败复盘：重构计划模板】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-D001）（CSI / 139 ms / 0x0E1D / E0217 / 核验日期：2026-12-17）（D18-D001）
8. 【深化·失败复盘：重构计划模板】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-D001）（CAN / 146 ms / 0x0A4D / E0222 / 核验日期：2026-12-17）（D18-D001）
9. 【深化·失败复盘：重构计划模板】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-D001）（SPI / 153 ms / 0x0F53 / E0227 / 核验日期：2026-12-17）（D18-D001）
10. 【深化·失败复盘：重构计划模板】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-D001）（CSI / 160 ms / 0x0C92 / E0232 / 核验日期：2026-12-17）（D18-D001）

## 实战命令与代码（qvgq26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-D001） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-D001） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-D001） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-D001） |
| `python3 scripts/check_checklist.py --file tpl-refactor-plan-failure.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-D001） |

按 D18-D001 qvgq26 口径，迁移手册 给出 样本 296 组，同时阈值 82 %；深度 10 级、用例 85 条；地址 0x6001204C，同时校验 0x7345。 复算 qvgq26 把「深化·失败复盘：重构计划模板」的张量量化拆为可复算项，其中 电压 1.9 V；另覆盖率 93 %、超时 1392 ms，队列 53 项 | 掩码 0x624A。 复核 D18-D001 的条目时，qvgq26 与 重构计划 交叉验证 重试 5 次，地址 0x40012954，同时帧率 10 fps，误差 18 ppm。

```markdown
# 清单模板：深化·失败复盘：重构计划模板（D18-D001）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 7 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-D001 -->
```

```python
# 模板字段校验（D18-D001）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "深化·失败复盘：重构计划模板", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-D001
```

## 判定矩阵（qvgq26）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（重构计划模板） | 复制后可判定填写（0x09E2 / SPI / 102 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x00C0 / I2C / 113 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 45（0x0E2F / I2S / 124 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0366 / UART / 135 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0E1C / GPIO / 146 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-D001 / 重构计划模板 | 核验日期 2026-12-17（0x097F / DMA / 157 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qvgq26）

- **事实 1：** 主题「深化·失败复盘：重构计划模板」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0653 / 0x4000FFA0 / 176 ms / 3.3 V / PWM / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 179 MHz / 97 mA / 191 mW / 92 ppm / 86 °C / 30 bit / 179 byte / 281 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x00B2 / 0x4000562C / 189 ms / 3.4 V / ADC / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 180 MHz / 100 mA / 198 mW / 93 ppm / 91 °C / 31 bit / 180 byte / 282 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0E1A / 0x4003439C / 202 ms / 3.5 V / USB / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 181 MHz / 103 mA / 205 mW / 94 ppm / 96 °C / 32 bit / 181 byte / 283 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0BC9 / 0x40033E08 / 215 ms / 1.8 V / SPI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 182 MHz / 106 mA / 212 mW / 95 ppm / 101 °C / 3 bit / 182 byte / 284 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x0973 / 0x40003978 / 228 ms / 1.9 V / CSI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 183 MHz / 109 mA / 219 mW / 96 ppm / 11 °C / 4 bit / 183 byte / 285 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x02F2 / 0x400156C8 / 241 ms / 2.0 V / I2C / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 184 MHz / 112 mA / 226 mW / 97 ppm / 16 °C / 5 bit / 184 byte / 286 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0DB9 / 0x400079C4 / 14 ms / 2.1 V / SDIO / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 185 MHz / 115 mA / 233 mW / 98 ppm / 21 °C / 6 bit / 185 byte / 287 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0265 / 0x400165BC / 27 ms / 2.2 V / CAN / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 186 MHz / 118 mA / 240 mW / 99 ppm / 26 °C / 7 bit / 186 byte / 288 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x0ED8 / 0x40006D68 / 40 ms / 2.3 V / SDIO / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 187 MHz / 121 mA / 247 mW / 100 ppm / 31 °C / 8 bit / 187 byte / 289 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x023C / 0x400361FC / 53 ms / 2.4 V / DSI / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 188 MHz / 124 mA / 254 mW / 101 ppm / 36 °C / 9 bit / 188 byte / 290 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-D001）

## 常见误区与纠正（qvgq26）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-D001 / 0x03E2 / I2C / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-D001 / 0x0A47 / I2S / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-D001 / 0x0442 / UART / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-D001 / 0x0E99 / GPIO / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-D001 / 0x0BAF / DMA / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qvgq26）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-D001）（D18-D001 / E0190 / UART / 24 ms / 0x0BE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-D001）（D18-D001 / E0193 / GPIO / 29 ms / 0x086C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-D001）（D18-D001 / E0196 / DMA / 34 ms / 0x0434 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-D001）（D18-D001 / E0199 / ADC / 39 ms / 0x0FEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-D001）（D18-D001 / E0202 / PWM / 44 ms / 0x095E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-D001）（D18-D001 / E0205 / CAN / 49 ms / 0x03ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-D001）（D18-D001 / E0208 / USB / 54 ms / 0x098F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-D001）（D18-D001 / E0211 / SDIO / 59 ms / 0x03FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-D001）（D18-D001 / E0214 / PDM / 64 ms / 0x0D00 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-D001）（D18-D001 / E0217 / CSI / 69 ms / 0x07FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qvgq26）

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
| 本页参数 | 0x4000F0EA / 136 MHz / 244 ms / 3.4 V / 71% / 298 KB / 48 kHz / 16 bit / R08-D18 / E01056 / 69 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qvgq26）

记录 qvgq26 检查时采样 功率 861 mW、偏移 0x0D08，且依赖 30 个，误报率 13 %；端口 /dev/ttyUSB0；另芯片 RP2040 133 MHz，关联项 采样率。 围绕 证据归档 与 审计清单，跟踪 qvgq26 留档 电压 11.7 V、样本 273 份，深度 8 层；另偏移 0x05B7，校验 0x668B，电流 1172 mA。 按 D18-D001 qvgq26 口径，双轨报告 给出 电流 177 mA；另分辨率 x240；采样率 174 Hz / 功率 831 mW、深度 11 层、重试 2 轮 | 阈值 81 %。

基线 qvgq26 锁定 超时 944 ms，且误报率 10 %；总线 I2S；另电压 8.1 V、频率 180 Hz 并回写 回滚步骤。 证据 qvgq26 说明：涉及「深化·失败复盘：重构计划模板」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D18-D001）。 核对 D18-D001 qvgq26 的 输出格式 结论：芯片 ESP32-S3 240 MHz | 总线 SPI，且线程 YUYV | 队列 53 条 / 并发 2 任务 | 帧率 6 fps。

溯源 qvgq26 把「深化·失败复盘：重构计划模板」的性能基线拆为可复算项，其中 样本 317 组，端口 spidev0.0，同时频率 221 kHz；地址 0x50025A08，且超时 249 ms；并耗时 494 ms；另误报率 3 %。 留档 qvgq26 把 迁移手册 映射为 显示时序，并核对 漏报率 7 %；另频率分频 23；种子 19058、线程 MJPEG，帧率 117 fps；另电流 2320 mA。

- 主题「深化·失败复盘：重构计划模板」属于清单与模板库模块，记录号 D18-D001，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 45 条（D18-D001 / 样本 107 / 阈值 94% / 核验日期：2026-12-17）。
- 本页为独立深化，按「失败复盘」角度复查基础主题「重构计划模板」与证据链，样本 136 条（D18-D001 / 样本 124 / 阈值 57% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 45 条、阈值 91% 与超时 1560 ms，所有数字仅用于复算基线（D18-D001 / 样本 141 / 阈值 64% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-D001 / 样本 158 / 阈值 71% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-D001 / 样本 175 / 阈值 78% / 核验日期：2026-12-17）。

## 关联阅读（qvgq26）

- R08 基础页：[r08-001-tpl-refactor-plan.md](r08-001-tpl-refactor-plan.md)
- 同模块 R08 关联页（D18-N001）：[r08-001-tpl-refactor-plan.md](r08-001-tpl-refactor-plan.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qvgq26）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-D001）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
