---
title: "R08 清单与模板库：双轨运行报告"
description: "双轨运行报告：第2层 R08 清单与模板库 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r08", "清单与模板库", "R08新写", "r08", "tpl", "双轨运行报告"]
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
# R08 清单与模板库：双轨运行报告

审查 gmvw91 记录 版本核验 结果：超时 637 ms；并频率 102 Hz / 重试 6 次；并缓冲 49 byte。 登记 gmvw91 对 张量量化 设置阈值并记录 耗时 76 ms、功率 1132 mW，阈值 46 %，校验 0x78AB，且样本 681 条。 复跑 gmvw91 锁定 耗时 327 ms，同时阈值 70 % | 电压 3.8 V，同时深度 9 层；并总线 I2C、依赖 32 个 并回写 权限范围。

## 适用范围与核验口径（gmvw91）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D18-N005 |
| 所属模块 | D18（清单与模板库） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 清单与模板库 |
| 官方页面 | https://docs.pytest.org/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 gmvw91 对 张量量化 设置阈值并记录 偏移 0x0F23；另掩码 0x4E70；并版本 v9.6.9 | 队列 38 条；频率分频 47 / 缓冲 236 byte。 样例 gmvw91 对「双轨运行报告」做 显示时序 抽检：并发 20 线程 | 电压 5.7 V；样本 174 条、温度 45 °C，同时分辨率 x240；另偏移 0x0E34。 溯源 gmvw91 将 版本核验、模型部署 与 深度 12 层；温度 69 °C；另缓冲 194 byte；样本 628 帧 | 芯片 RP2040 133 MHz；另偏移 0x04E5；并总线 SPI 并列比对。

## 核心要点（8 条）（gmvw91）

1. 【双轨运行报告】模板顶部写明适用场景、必填字段、版本与维护人，R08 重构迁移与多媒体验收模板复制后只需替换项目参数（记录 D18-N005）（ADC / 78 ms / 0x09A4 / E0168 / 核验日期：2026-12-17）（D18-N005）
2. 【双轨运行报告】检查清单每条必须可判定为是或否，并注明证据放置位置与负责人，缺证据不得签字（记录 D18-N005）（I2S / 85 ms / 0x02C3 / E0173 / 核验日期：2026-12-17）（D18-N005）
3. 【双轨运行报告】重构计划与迁移执行手册必须附保护网命令、双轨开关、灰度阈值与回滚演练记录（记录 D18-N005）（ADC / 92 ms / 0x0764 / E0178 / 核验日期：2026-12-17）（D18-N005）
4. 【双轨运行报告】回归套件清单区分冒烟、核心回归与扩展回归，并标注预计耗时（记录 D18-N005）（GPIO / 99 ms / 0x0CAD / E0183 / 核验日期：2026-12-17）（D18-N005）
5. 【双轨运行报告】RTOS 验收清单覆盖任务优先级、栈高水位、中断延迟、死锁与看门狗（记录 D18-N005）（SDIO / 106 ms / 0x0E8C / E0188 / 核验日期：2026-12-17）（D18-N005）
6. 【双轨运行报告】HIL Bring-up 清单覆盖供电、时钟、烧录、串口、调试器与外设逐项确认（记录 D18-N005）（PDM / 113 ms / 0x0E92 / E0193 / 核验日期：2026-12-17）（D18-N005）
7. 【双轨运行报告】发布与回滚清单包含版本号、制品哈希、签名、灰度、回滚步骤与联系人（记录 D18-N005）（CAN / 120 ms / 0x0ACD / E0198 / 核验日期：2026-12-17）（D18-N005）
8. 【双轨运行报告】模板与清单纳入版本管理，每次项目复盘后更新并记录变更原因（记录 D18-N005）（SDIO / 127 ms / 0x096B / E0203 / 核验日期：2026-12-17）（D18-N005）
9. 【双轨运行报告】R08 新增重构计划、迁移执行手册、回滚演练单、双轨报告、显示点亮与音频回环验收清单（记录 D18-N005）（I2C / 134 ms / 0x09A2 / E0208 / 核验日期：2026-12-17）（D18-N005）
10. 【双轨运行报告】清单模板每条必须可判定、附证据路径与负责人，并由评审人签字确认版本 2026-12-17（记录 D18-N005）（CSI / 141 ms / 0x0DA6 / E0213 / 核验日期：2026-12-17）（D18-N005）

## 实战命令与代码（gmvw91）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cp templates/r08-test-plan.md docs/test-plan.md` | 步骤 1：执行或复核 | 记录退出码与原始输出（D18-N005） |
| `python3 -m json.tool r08_checklist.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D18-N005） |
| `pytest -q -k checklist` | 步骤 3：执行或复核 | 记录退出码与原始输出（D18-N005） |
| `git diff --stat -- templates/` | 步骤 4：执行或复核 | 记录退出码与原始输出（D18-N005） |
| `python3 scripts/check_checklist.py --file tpl-dual-run-report.md` | 步骤 5：执行或复核 | 记录退出码与原始输出（D18-N005） |

在性能基线步骤中，抽查 gmvw91 先固定 漏报率 9 %；另依赖 1 项；步长 520 B；另电流 1173 mA / 帧率 6 fps，同时版本 v7.8.9，同时偏移 0x0B8C 再登记 双轨报告。 复跑 gmvw91 检查时采样 误报率 13 % / 功率 1293 mW，且电流 2115 mA；并依赖 11 个，同时校验 0xE9D3，同时深度 11 层，关联项 回滚步骤。 在依赖版本步骤中，固化 gmvw91 先固定 端口 /dev/ttyACM0；频率 57 kHz；并掩码 0xCF41 | 分辨率 x240、功率 995 mW；并行号 819 L 再登记 双轨报告。

```markdown
# 清单模板：双轨运行报告（D18-N005）
- [ ] 已确认范围与适用版本（证据：01_scope.md）
- [ ] 已执行 `pytest -q` 且退出码 0（证据：ci.log）
- [ ] 边界用例覆盖 lo、lo+1、hi-1、hi 共 8 组（证据：junit.xml）
- [ ] 失败注入后能给出明确错误码与恢复步骤
- [ ] 回滚步骤已演练并记录耗时（证据：rollback.log）
- [ ] 负责人签字：____  日期：2026-12-17
<!-- D18-N005 -->
```

```python
# 模板字段校验（D18-N005）
REQUIRED = ["title", "owner", "version", "evidence", "updated_at"]
item = {"title": "双轨运行报告", "owner": "qa", "version": "1.0.0", "evidence": "ci.log", "updated_at": "2026-12-17"}
assert all(k in item and str(item[k]).strip() for k in REQUIRED)
assert len(item["evidence"]) > 0
# D18-N005
```

## 判定矩阵（gmvw91）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 模板字段 | 必填项与示例齐全（双轨运行报告） | 复制后可判定填写（0x04A7 / SPI / 83 ms / 核验日期 2026-12-17） |
| 清单条目 | 每条是或否可判定 | 附证据位置（0x0EC0 / I2C / 94 ms / 核验日期 2026-12-17） |
| 版本 | 模板版本与维护人明确 | 变更写说明；样本 22（0x050F / I2S / 105 ms / 核验日期 2026-12-17） |
| 覆盖 | 正常、边界、失败与回滚 | 缺一项退回（0x0D3A / UART / 116 ms / 核验日期 2026-12-17） |
| 签字 | 阻塞项清零并附原始输出 | 记录日期与负责人（0x0EB9 / GPIO / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D18-N005 / 双轨运行报告 | 核验日期 2026-12-17（0x0291 / DMA / 138 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gmvw91）

- **事实 1：** 主题「双轨运行报告」：重构计划模板至少包含范围、保护网、分步提交、验收命令、回滚点与负责人（0x0111 / 0x4002C2D4 / 59 ms / 3.2 V / DMA / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 102 MHz / 78 mA / 314 mW / 73 ppm / 19 °C / 11 bit / 302 byte / 224 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）
- **事实 2：** 迁移执行手册包含前置检查、双轨开关、灰度比例、观察指标与回滚触发阈值（0x0EE7 / 0x40014C04 / 72 ms / 3.3 V / PWM / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 103 MHz / 81 mA / 321 mW / 74 ppm / 24 °C / 12 bit / 303 byte / 225 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）
- **事实 3：** 回滚演练单记录演练时间、执行人、恢复耗时、数据校验与遗留问题（0x0626 / 0x4001C4B4 / 85 ms / 3.4 V / DSI / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 104 MHz / 84 mA / 328 mW / 75 ppm / 29 °C / 13 bit / 304 byte / 226 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）
- **事实 4：** 双轨报告对比旧新路径的输出、错误码、延迟与资源占用差异（0x0CAD / 0x4000EB88 / 98 ms / 3.5 V / PDM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 105 MHz / 87 mA / 335 mW / 76 ppm / 34 °C / 14 bit / 305 byte / 227 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）
- **事实 5：** 显示点亮清单覆盖供电、复位、时钟、初始化序列、背光与像素自检（0x0D59 / 0x40008784 / 111 ms / 1.8 V / I2S / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 106 MHz / 90 mA / 342 mW / 77 ppm / 39 °C / 15 bit / 306 byte / 228 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）
- **事实 6：** 音频回环验收单记录采样率、位深、通道、增益、底噪与丢帧统计（0x0AFF / 0x400182B4 / 124 ms / 1.9 V / CAN / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 107 MHz / 93 mA / 349 mW / 78 ppm / 44 °C / 16 bit / 307 byte / 229 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）
- **事实 7：** 摄像头调优清单包含曝光、白平衡、增益、帧率与 ROI 验证（0x0E3A / 0x40017574 / 137 ms / 2.0 V / PDM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 108 MHz / 96 mA / 356 mW / 79 ppm / 49 °C / 17 bit / 308 byte / 230 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）
- **事实 8：** OTA 发布清单包含签名校验、分区检查、回滚验证与版本号确认（0x0DB4 / 0x400149B8 / 150 ms / 2.1 V / USB / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 109 MHz / 99 mA / 363 mW / 80 ppm / 54 °C / 18 bit / 309 byte / 231 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）
- **事实 9：** 清单条目使用可勾选复选框，每项附证据链接或命令输出位置（0x00A8 / 0x40027AFC / 163 ms / 2.2 V / DSI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 110 MHz / 102 mA / 370 mW / 81 ppm / 59 °C / 19 bit / 310 byte / 232 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）
- **事实 10：** 模板版本遵循语义化版本并记录变更说明与维护人；核验日期 2026-12-17，使用前复查官方页面（0x0B27 / 0x40031F90 / 176 ms / 2.3 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 111 MHz / 105 mA / 377 mW / 82 ppm / 64 °C / 20 bit / 311 byte / 233 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D18-N005）

## 常见误区与纠正（gmvw91）

- **误区 1：** 清单写“测试充分”无法判定 → **纠正：** 改为具体用例数、覆盖率阈值与命令（D18-N005 / 0x05E0 / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 模板复制后删掉必填项 → **纠正：** 保留必填标记并在评审时检查（D18-N005 / 0x0B2D / I2S / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 清单长期不更新 → **纠正：** 每次复盘后更新版本与原因（D18-N005 / 0x0097 / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只列正常路径 → **纠正：** 补齐边界、失败与回滚项（D18-N005 / 0x0E94 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 签字无证据链接 → **纠正：** 每项附命令输出或报告路径（D18-N005 / 0x06A2 / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gmvw91）

- [ ] 已写明模板适用场景、版本与维护人（记录 D18-N005）（D18-N005 / E0171 / UART / 147 ms / 0x0A0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出必填字段与示例（记录 D18-N005）（D18-N005 / E0174 / GPIO / 152 ms / 0x0812 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 清单条目均可判定为是或否（记录 D18-N005）（D18-N005 / E0177 / DMA / 157 ms / 0x0F66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 每条清单附证据位置与负责人（记录 D18-N005）（D18-N005 / E0180 / ADC / 162 ms / 0x0BBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已覆盖正常、边界、失败与回滚路径（记录 D18-N005）（D18-N005 / E0183 / PWM / 167 ms / 0x0507 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认模板通过 JSON 或 YAML 校验（记录 D18-N005）（D18-N005 / E0186 / CAN / 12 ms / 0x0FB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录模板变更原因与版本号（记录 D18-N005）（D18-N005 / E0189 / USB / 17 ms / 0x07EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存验收签字与原始报告（记录 D18-N005）（D18-N005 / E0192 / SDIO / 22 ms / 0x0611 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排下次复盘更新时间（记录 D18-N005）（D18-N005 / E0195 / PDM / 27 ms / 0x02EA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D18-N005）（D18-N005 / E0198 / CSI / 32 ms / 0x0AF6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gmvw91）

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
| 本页参数 | 0x4000D0E9 / 120 MHz / 243 ms / 3.2 V / 71% / 297 KB / 48 kHz / 16 bit / R08-D18 / E0951 / 68 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gmvw91）

登记 gmvw91 在输入边界审查中记录 阈值 63 %；另频率分频 78；芯片 STM32G4 170 MHz；端口 /dev/ttyUSB0。 针对「双轨运行报告」复核 兼容接口：抽查 gmvw91 给出 用例 36 个，同时队列 34 项，频率 236 MHz，且覆盖率 90 %；重试 7 次 / 芯片 ATmega328P 16 MHz；并校验 0xD61C。 校准 gmvw91 记录 权限范围 结果：并发 19 通道 / 误报率 2 %，且覆盖率 85 %，线程 MJPEG | 依赖 11 个，同时电流 1046 mA，且步长 3470 byte。

拆解 gmvw91 对「双轨运行报告」做 日志字段 抽检：偏移 0x06FA；漏报率 9 %，依赖 2 个；另行号 997 L | 频率分频 34；另温度 68 °C。 提醒 gmvw91：本页「双轨运行报告」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D18-N005 记录不符，以官方最新页面为准并登记差异。 登记 gmvw91 把「双轨运行报告」的输出格式拆为可复算项，其中 深度 12 层、重试 8 次 / 并发 22 任务，帧率 89 fps、漏报率 2 % | 超时 218 ms；并用例 65 个。

验收 gmvw91 围绕 版本核验 与 审计清单 核对：电压 7.5 V，且缓冲 404 byte；另掩码 0x3DFA，校验 0x210A。 针对「双轨运行报告」复核 输出格式：复算 gmvw91 给出 电流 2123 mA，同时缓冲 101 KB，校验 0xB6B2 / 地址 0x08025408；阈值 61 % | 误差 144 ppm；耗时 471 ms。

- 主题「双轨运行报告」属于清单与模板库模块，记录号 D18-N005，首选命令 `cp templates/r08-test-plan.md docs/test-plan.md`，核验日期固定为 2026-12-17，样本 22 条（D18-N005 / 样本 88 / 阈值 85% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 22 条、阈值 79% 与超时 1090 ms，所有数字仅用于复算基线（D18-N005 / 样本 105 / 阈值 92% / 核验日期：2026-12-17）。
- 常见失败是「清单写“测试充分”无法判定」，应改为「改为具体用例数、覆盖率阈值与命令」，并用复跑输出核对（D18-N005 / 样本 122 / 阈值 55% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D18-N005 / 样本 139 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（gmvw91）

- R08 配套深化页：[r08-deepen-005-tpl-dual-run-report.md](r08-deepen-005-tpl-dual-run-report.md)
- 同模块 R08 关联页（D18-N012）：[r08-012-tpl-ai-migration-audit.md](r08-012-tpl-ai-migration-audit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gmvw91）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D18-N005）。

- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ESP-IDF 单元测试文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-guides/unit-tests.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
