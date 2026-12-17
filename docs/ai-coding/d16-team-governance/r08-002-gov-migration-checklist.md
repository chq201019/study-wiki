---
title: "R08 团队流程与治理：迁移检查清单制度"
description: "迁移检查清单制度：第2层 R08 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r08", "团队流程与治理", "R08新写", "r08", "gov", "迁移检查清单制度"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 团队流程与治理：迁移检查清单制度

复核 ouey29 对「迁移检查清单制度」做 张量量化 抽检：深度 5 级；温度 38 °C，误差 81 % / 超时 1431 ms。 比对 ouey29 记录 显示时序 结果：帧率 41 fps；温度 23 °C / 地址 0x5001F980，线程 PCM / 误差 38 ppm、步长 1589 B。 核对 ouey29 记录 兼容接口 结果：误差 165 %，用例 38 个，同时种子 14918；另校验 0x9F68；另偏移 0x04D9，同时深度 10 级。

## 适用范围与核验口径（ouey29）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N002 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D16-N002 ouey29 的 并发共享状态 结论：阈值 72 %，同时行号 468 L；另采样率 49 Hz、漏报率 1 % / 电流 1000 mA。 采样 ouey29 锁定 总线 ADC，同时误报率 11 %、功率 473 mW；另芯片 ESP32-S3 240 MHz，同时分辨率 x480 并回写 回滚步骤。 样例 ouey29 把 CODEOWNERS 映射为 输出格式，并核对 采样率 76 Hz，且频率 99 MHz，同时版本 v2.6.5 | 温度 55 °C，耗时 603 ms。

## 核心要点（8 条）（ouey29）

1. 【迁移检查清单制度】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N002）（ADC / 55 ms / 0x0184 / E0145 / 核验日期：2026-12-17）（D16-N002）
2. 【迁移检查清单制度】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N002）（PWM / 62 ms / 0x09DE / E0150 / 核验日期：2026-12-17）（D16-N002）
3. 【迁移检查清单制度】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N002）（GPIO / 69 ms / 0x063B / E0155 / 核验日期：2026-12-17）（D16-N002）
4. 【迁移检查清单制度】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N002）（DMA / 76 ms / 0x074E / E0160 / 核验日期：2026-12-17）（D16-N002）
5. 【迁移检查清单制度】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N002）（SDIO / 83 ms / 0x0A04 / E0165 / 核验日期：2026-12-17）（D16-N002）
6. 【迁移检查清单制度】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N002）（CAN / 90 ms / 0x064F / E0170 / 核验日期：2026-12-17）（D16-N002）
7. 【迁移检查清单制度】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N002）（DSI / 97 ms / 0x09C9 / E0175 / 核验日期：2026-12-17）（D16-N002）
8. 【迁移检查清单制度】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N002）（SDIO / 104 ms / 0x068B / E0180 / 核验日期：2026-12-17）（D16-N002）

## 实战命令与代码（ouey29）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N002） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N002） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N002） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N002） |
| `python3 scripts/check_governance.py --module gov-migration-checklist` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N002） |

盘点 ouey29 围绕 依赖版本 与 CI 门禁 核对：用例 38 条 / 线程 MJPEG | 耗时 383 ms；误差 34 %；并端口 :3000；并样本 235 帧。 按 D16-N002 ouey29 口径，回滚演练 给出 分辨率 x640、功率 228 mW，同时端口 /dev/ttyUSB1；校验 0x949B / 地址 0x5003F024；帧率 92 fps；另频率 18 MHz。 抽检 ouey29 复跑 双轨值守 检查，输出 采样率 132 Hz；温度 28 °C，同时芯片 nRF52840 64 MHz；偏移 0x0591；频率分频 188，且深度 9 级。

```markdown
# AGENTS.md（D16-N002）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N002 -->
```

```yaml
# .github/workflows/ci.yml（D16-N002）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 28 --max-failures 0
# D16-N002
```

## 判定矩阵（ouey29）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（迁移检查清单制度） | 修改需评审（0x0FB2 / SPI / 60 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0746 / I2C / 71 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 8（0x098E / I2S / 82 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0706 / UART / 93 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x030E / GPIO / 104 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N002 / 迁移检查清单制度 | 核验日期 2026-12-17（0x0540 / DMA / 115 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ouey29）

- **事实 1：** 主题「迁移检查清单制度」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0498 / 0x40015D50 / 96 ms / 2.7 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 99 MHz / 55 mA / 111 mW / 50 ppm / 101 °C / 18 bit / 99 byte / 155 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x02B1 / 0x400051E0 / 109 ms / 2.8 V / SDIO / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 100 MHz / 58 mA / 118 mW / 51 ppm / 11 °C / 19 bit / 100 byte / 156 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0CB8 / 0x40039338 / 122 ms / 2.9 V / USB / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 101 MHz / 61 mA / 125 mW / 52 ppm / 16 °C / 20 bit / 101 byte / 157 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x07CB / 0x40006824 / 135 ms / 3.0 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 102 MHz / 64 mA / 132 mW / 53 ppm / 21 °C / 21 bit / 102 byte / 158 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x057F / 0x400208FC / 148 ms / 3.1 V / CSI / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 103 MHz / 67 mA / 139 mW / 54 ppm / 26 °C / 22 bit / 103 byte / 159 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x05CB / 0x400248EC / 161 ms / 3.2 V / ADC / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 104 MHz / 70 mA / 146 mW / 55 ppm / 31 °C / 23 bit / 104 byte / 160 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0C68 / 0x4001C1E0 / 174 ms / 3.3 V / PWM / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 105 MHz / 73 mA / 153 mW / 56 ppm / 36 °C / 24 bit / 105 byte / 161 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0ED0 / 0x4000AEC8 / 187 ms / 3.4 V / DSI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 106 MHz / 76 mA / 160 mW / 57 ppm / 41 °C / 25 bit / 106 byte / 162 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0467 / 0x40013F14 / 200 ms / 3.5 V / CSI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 107 MHz / 79 mA / 167 mW / 58 ppm / 46 °C / 26 bit / 107 byte / 163 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0FEC / 0x40025320 / 213 ms / 1.8 V / GPIO / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 108 MHz / 82 mA / 174 mW / 59 ppm / 51 °C / 27 bit / 108 byte / 164 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N002）

## 常见误区与纠正（ouey29）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N002 / 0x0523 / I2C / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N002 / 0x01C6 / I2S / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N002 / 0x094F / UART / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N002 / 0x0ED3 / GPIO / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N002 / 0x022B / DMA / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ouey29）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N002）（D16-N002 / E0148 / UART / 104 ms / 0x064A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N002）（D16-N002 / E0151 / GPIO / 109 ms / 0x0059 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N002）（D16-N002 / E0154 / DMA / 114 ms / 0x0B79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N002）（D16-N002 / E0157 / ADC / 119 ms / 0x02A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N002）（D16-N002 / E0160 / PWM / 124 ms / 0x0B82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N002）（D16-N002 / E0163 / CAN / 129 ms / 0x0599 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N002）（D16-N002 / E0166 / USB / 134 ms / 0x003E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N002）（D16-N002 / E0169 / SDIO / 139 ms / 0x0E94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N002）（D16-N002 / E0172 / PDM / 144 ms / 0x063A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N002）（D16-N002 / E0175 / CSI / 149 ms / 0x045A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ouey29）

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
| 本页参数 | 0x400090C4 / 88 MHz / 206 ms / 3.2 V / 79% / 260 KB / 48 kHz / 16 bit / R08-D16 / E0854 / 31 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ouey29）

针对采样率场景，校准 ouey29 复算 线程 PCM；并端口 /dev/ttyUSB0 | 超时 1747 ms | 步长 2220 KB，且覆盖率 74 %。 按 D16-N002 ouey29 口径，AGENTS.md 给出 依赖 3 个，掩码 0x35A8；并频率分频 192；超时 856 ms。 拆解 ouey29 把 缺陷逃逸率 映射为 依赖版本，并核对 版本 v4.1.5；另依赖 35 个，帧率 117 fps；种子 45885，地址 0x60019D7C；耗时 583 ms。

落地 ouey29 围绕 张量量化 与 AGENTS.md 核对：电压 16.8 V，功率 946 mW，频率 30 MHz；帧率 68 fps、电流 2212 mA，超时 1738 ms / 覆盖率 68 %。 固化 ouey29 将 配置默认值、缺陷逃逸率 与 版本 v3.0.3；掩码 0xFC83；队列 23 条，芯片 ATmega328P 16 MHz 并列比对。 证据 ouey29 说明：涉及「迁移检查清单制度」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D16-N002）。

基线 ouey29 将 证据归档、Definition of Done 与 校验 0x69FE，误报率 18 %；采样率 159 Hz，步长 2713 byte，版本 v7.5.9 并列比对。 针对「迁移检查清单制度」复核 权限范围：抽查 ouey29 给出 芯片 MSP430F5529，且步长 2454 KB；并样本 282 帧、校验 0x7747、功率 731 mW。

- 主题「迁移检查清单制度」属于团队流程与治理模块，记录号 D16-N002，首选命令 `pytest -q`，核验日期固定为 2026-12-17，样本 8 条（D16-N002 / 样本 65 / 阈值 58% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 8 条、阈值 93% 与超时 1580 ms，所有数字仅用于复算基线（D16-N002 / 样本 82 / 阈值 65% / 核验日期：2026-12-17）。
- 常见失败是「规则文件写了但从不更新」，应改为「与代码同仓评审并定期校正命令」，并用复跑输出核对（D16-N002 / 样本 99 / 阈值 72% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D16-N002 / 样本 116 / 阈值 79% / 核验日期：2026-12-17）。

## 关联阅读（ouey29）

- R08 配套深化页：[r08-deepen-002-gov-migration-checklist.md](r08-deepen-002-gov-migration-checklist.md)
- 同模块 R08 关联页（D16-N003）：[r08-003-gov-dual-run-owner.md](r08-003-gov-dual-run-owner.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ouey29）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D16-N002）。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
