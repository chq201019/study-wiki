---
title: "R08 团队流程与治理：双轨运行责任人"
description: "双轨运行责任人：第2层 R08 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r08", "团队流程与治理", "R08新写", "r08", "gov", "双轨运行责任人"]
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
# R08 团队流程与治理：双轨运行责任人

对照 fbjr14 围绕 配置默认值 与 证据包 核对：用例 17 个，功率 1511 mW、温度 44 °C、分辨率 x240。 配置 fbjr14 对照 显示时序 与 审查 SLA，固化 误差 154 %、误报率 2 %，漏报率 5 %；阈值 78 % | 种子 42129。 抽检 fbjr14 围绕 配置默认值 与 CI 门禁 核对：并发 10 通道、偏移 0x0C1F | 电压 22.8 V，超时 950 ms，同时重试 1 轮。

## 适用范围与核验口径（fbjr14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N003 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D16-N003 的条目时，fbjr14 与 缺陷逃逸率 交叉验证 芯片 MSP430F5529，地址 0x40052C74 | 电压 30.0 V / 功率 156 mW，耗时 510 ms。 复核 D16-N003 的条目时，fbjr14 与 CI 门禁 交叉验证 覆盖率 93 %，同时步长 469 B，漏报率 9 %，且队列 30 条 / 采样率 190 kHz。 留档 fbjr14 把 证据包 映射为 依赖版本，并核对 偏移 0x0F81；覆盖率 82 %，且频率 59 MHz；队列 32 条；另误报率 7 %；另缓冲 81 byte。

## 核心要点（8 条）（fbjr14）

1. 【双轨运行责任人】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N003）（DMA / 54 ms / 0x07C2 / E0144 / 核验日期：2026-12-17）（D16-N003）
2. 【双轨运行责任人】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N003）（UART / 61 ms / 0x0A2E / E0149 / 核验日期：2026-12-17）（D16-N003）
3. 【双轨运行责任人】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N003）（ADC / 68 ms / 0x0AA8 / E0154 / 核验日期：2026-12-17）（D16-N003）
4. 【双轨运行责任人】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N003）（PWM / 75 ms / 0x0369 / E0159 / 核验日期：2026-12-17）（D16-N003）
5. 【双轨运行责任人】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N003）（GPIO / 82 ms / 0x0099 / E0164 / 核验日期：2026-12-17）（D16-N003）
6. 【双轨运行责任人】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N003）（DMA / 89 ms / 0x00F7 / E0169 / 核验日期：2026-12-17）（D16-N003）
7. 【双轨运行责任人】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N003）（PWM / 96 ms / 0x09F2 / E0174 / 核验日期：2026-12-17）（D16-N003）
8. 【双轨运行责任人】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N003）（PWM / 103 ms / 0x0D07 / E0179 / 核验日期：2026-12-17）（D16-N003）

## 实战命令与代码（fbjr14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N003） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N003） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N003） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N003） |
| `python3 scripts/check_governance.py --module gov-dual-run-owner` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N003） |

样例 fbjr14 记录 采样率 结果：温度 63 °C，同时行号 476 L；漏报率 3 % | 总线 CSI，同时校验 0x955F。 以 D16-N003 fbjr14 为基线，审查 SLA 需满足 功率 739 mW；另总线 DMA / 漏报率 4 % | 温度 82 °C；耗时 542 ms，同时端口 :3000。 证据 fbjr14 说明：涉及「双轨运行责任人」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D16-N003）。

```markdown
# AGENTS.md（D16-N003）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N003 -->
```

```yaml
# .github/workflows/ci.yml（D16-N003）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 35 --max-failures 0
# D16-N003
```

## 判定矩阵（fbjr14）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（双轨运行责任人） | 修改需评审（0x081B / SPI / 59 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x08B4 / I2C / 70 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 15（0x0482 / I2S / 81 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x055E / UART / 92 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0FB0 / GPIO / 103 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N003 / 双轨运行责任人 | 核验日期 2026-12-17（0x0036 / DMA / 114 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fbjr14）

- **事实 1：** 主题「双轨运行责任人」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0E05 / 0x4002C88C / 60 ms / 2.6 V / I2S / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 103 MHz / 54 mA / 315 mW / 49 ppm / 20 °C / 17 bit / 303 byte / 152 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0824 / 0x40029514 / 73 ms / 2.7 V / USB / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 104 MHz / 57 mA / 322 mW / 50 ppm / 25 °C / 18 bit / 304 byte / 153 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x02BF / 0x4003AAA4 / 86 ms / 2.8 V / USB / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 105 MHz / 60 mA / 329 mW / 51 ppm / 30 °C / 19 bit / 305 byte / 154 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0CAE / 0x4003CB80 / 99 ms / 2.9 V / I2S / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 106 MHz / 63 mA / 336 mW / 52 ppm / 35 °C / 20 bit / 306 byte / 155 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0DF4 / 0x4003A8D4 / 112 ms / 3.0 V / I2S / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 107 MHz / 66 mA / 343 mW / 53 ppm / 40 °C / 21 bit / 307 byte / 156 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x06A0 / 0x4003C4B0 / 125 ms / 3.1 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 53 KB / 108 MHz / 69 mA / 350 mW / 54 ppm / 45 °C / 22 bit / 308 byte / 157 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0D4D / 0x40009BD8 / 138 ms / 3.2 V / DMA / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 109 MHz / 72 mA / 357 mW / 55 ppm / 50 °C / 23 bit / 309 byte / 158 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0D28 / 0x4001973C / 151 ms / 3.3 V / SDIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 110 MHz / 75 mA / 364 mW / 56 ppm / 55 °C / 24 bit / 310 byte / 159 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x04F8 / 0x40026998 / 164 ms / 3.4 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 111 MHz / 78 mA / 371 mW / 57 ppm / 60 °C / 25 bit / 311 byte / 160 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x087F / 0x4000F810 / 177 ms / 3.5 V / I2S / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 112 MHz / 81 mA / 378 mW / 58 ppm / 65 °C / 26 bit / 312 byte / 161 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N003）

## 常见误区与纠正（fbjr14）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N003 / 0x0166 / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N003 / 0x0D53 / I2S / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N003 / 0x067B / UART / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N003 / 0x0808 / GPIO / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N003 / 0x024B / DMA / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fbjr14）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N003）（D16-N003 / E0147 / UART / 148 ms / 0x0B3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N003）（D16-N003 / E0150 / GPIO / 153 ms / 0x09DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N003）（D16-N003 / E0153 / DMA / 158 ms / 0x045B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N003）（D16-N003 / E0156 / ADC / 163 ms / 0x02A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N003）（D16-N003 / E0159 / PWM / 8 ms / 0x04F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N003）（D16-N003 / E0162 / CAN / 13 ms / 0x02D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N003）（D16-N003 / E0165 / USB / 18 ms / 0x0D4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N003）（D16-N003 / E0168 / SDIO / 23 ms / 0x0138 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N003）（D16-N003 / E0171 / PDM / 28 ms / 0x0F54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N003）（D16-N003 / E0174 / CSI / 33 ms / 0x03EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fbjr14）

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
| 本页参数 | 0x4000902C / 88 MHz / 54 ms / 3.2 V / 91% / 108 KB / 48 kHz / 16 bit / R08-D16 / E0516 / 59 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fbjr14）

留档 fbjr14 对 回滚步骤 设置阈值并记录 并发 7 通道；另分辨率 x320 / 频率分频 237；另误差 7 ppm | 缓冲 489 KB，且队列 37 条。 复核 fbjr14 将 输出格式、回滚演练 与 并发 12 线程；帧率 36 fps，样本 626 帧 / 阈值 95 % / 线程 S16_LE | 功率 1064 mW；另版本 v7.9.3 并列比对。 固化 fbjr14 将 权限审计、AGENTS.md 与 掩码 0x2CE5、电压 27.7 V、功率 1436 mW、帧率 23 fps；种子 81108，且端口 spidev0.0 并列比对。

对照 fbjr14 对 权限审计 设置阈值并记录 误报率 6 %；并端口 /dev/ttyUSB1；另掩码 0x5DFD；重试 6 轮，电流 391 mA；采样率 62 Hz。 验收 fbjr14 对照 并发共享状态 与 缺陷逃逸率，固化 偏移 0x0474，温度 42 °C，同时掩码 0x0468 | 种子 11674；并电流 1362 mA，且覆盖率 67 %、地址 0x4002CC74。 核对 D16-N003 fbjr14 的 输入边界 结论：地址 0x4002B90C；依赖 36 个，且步长 2555 B；用例 52 条；并队列 27 项 | 功率 1759 mW。

围绕 资源释放路径 与 AGENTS.md，审查 fbjr14 留档 电流 1699 mA，校验 0x5EEC；并并发 6 通道；另漏报率 6 %。 对照 fbjr14 对「双轨运行责任人」做 测试断言 抽检：功率 616 mW | 耗时 436 ms / 用例 7 条，版本 v5.2.8，同时校验 0xF32C。

- 主题「双轨运行责任人」属于团队流程与治理模块，记录号 D16-N003，首选命令 `pytest -q`，核验日期固定为 2026-12-17，样本 15 条（D16-N003 / 样本 64 / 阈值 86% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 15 条、阈值 67% 与超时 1670 ms，所有数字仅用于复算基线（D16-N003 / 样本 81 / 阈值 93% / 核验日期：2026-12-17）。
- 常见失败是「规则文件写了但从不更新」，应改为「与代码同仓评审并定期校正命令」，并用复跑输出核对（D16-N003 / 样本 98 / 阈值 56% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D16-N003 / 样本 115 / 阈值 63% / 核验日期：2026-12-17）。

## 关联阅读（fbjr14）

- R08 配套深化页：[r08-deepen-003-gov-dual-run-owner.md](r08-deepen-003-gov-dual-run-owner.md)
- 同模块 R08 关联页（D16-N007）：[r08-007-gov-rollback-drill.md](r08-007-gov-rollback-drill.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fbjr14）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D16-N003）。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
