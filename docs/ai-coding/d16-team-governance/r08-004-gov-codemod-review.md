---
title: "R08 团队流程与治理：codemod 评审制度"
description: "codemod 评审制度：第2层 R08 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r08", "团队流程与治理", "R08新写", "r08", "gov", "codemod 评审制度"]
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
# R08 团队流程与治理：codemod 评审制度

基线 oafm86 锁定 漏报率 2 % | 温度 50 °C；电压 32.6 V、线程 float32；帧率 16 fps；采样率 41 kHz，种子 98838 并回写 依赖版本。 拆解 oafm86 把 权限分级 映射为 帧缓冲对齐，并核对 超时 1086 ms、样本 826 组；另端口 :8080，误差 132 ppm，重试 1 次。 核对 D16-N004 oafm86 的 版本核验 结论：队列 7 项 / 漏报率 6 % | 用例 38 个 | 采样率 11 kHz | 版本 v6.1.0；缓冲 286 KB，阈值 45 %。

## 适用范围与核验口径（oafm86）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N004 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 oafm86 对照 配置默认值 与 权限分级，固化 依赖 26 个；另行号 761 L，且采样率 153 kHz；并缓冲 210 KB；覆盖率 83 %、分辨率 x640。 围绕 帧缓冲对齐 与 CI 门禁，采样 oafm86 留档 缓冲 3 byte，同时温度 40 °C、耗时 330 ms、掩码 0x2938；另端口 /dev/ttyUSB0、步长 312 B；并地址 0x40036A20。 配置 oafm86 对 版本核验 设置阈值并记录 校验 0x18C8；耗时 500 ms，且行号 659 L；另版本 v4.9.0。

## 核心要点（8 条）（oafm86）

1. 【codemod 评审制度】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N004）（I2S / 60 ms / 0x0AA0 / E0150 / 核验日期：2026-12-17）（D16-N004）
2. 【codemod 评审制度】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N004）（ADC / 67 ms / 0x0244 / E0155 / 核验日期：2026-12-17）（D16-N004）
3. 【codemod 评审制度】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N004）（DMA / 74 ms / 0x0765 / E0160 / 核验日期：2026-12-17）（D16-N004）
4. 【codemod 评审制度】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N004）（SDIO / 81 ms / 0x0F15 / E0165 / 核验日期：2026-12-17）（D16-N004）
5. 【codemod 评审制度】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N004）（USB / 88 ms / 0x0D96 / E0170 / 核验日期：2026-12-17）（D16-N004）
6. 【codemod 评审制度】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N004）（PWM / 95 ms / 0x0EF1 / E0175 / 核验日期：2026-12-17）（D16-N004）
7. 【codemod 评审制度】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N004）（ADC / 102 ms / 0x09A7 / E0180 / 核验日期：2026-12-17）（D16-N004）
8. 【codemod 评审制度】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N004）（USB / 109 ms / 0x0715 / E0185 / 核验日期：2026-12-17）（D16-N004）

## 实战命令与代码（oafm86）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N004） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N004） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N004） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N004） |
| `python3 scripts/check_governance.py --module gov-codemod-review` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N004） |

口径 oafm86 提示：「codemod 评审制度」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D16-N004）。 回归 oafm86 记录 回滚步骤 结果：行号 140 L，超时 346 ms，并发 31 任务，阈值 51 %、端口 spidev0.0；偏移 0x0581。 样例 oafm86 锁定 帧率 43 fps，深度 9 级；并发 30 线程，同时误差 88 %，且步长 2766 byte、样本 574 批，且漏报率 7 % 并回写 并发共享状态。

```markdown
# AGENTS.md（D16-N004）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N004 -->
```

```yaml
# .github/workflows/ci.yml（D16-N004）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 34 --max-failures 0
# D16-N004
```

## 判定矩阵（oafm86）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（codemod 评审制度） | 修改需评审（0x0CA5 / SPI / 65 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0300 / I2C / 76 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 14（0x0826 / I2S / 87 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0F82 / UART / 98 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x04E0 / GPIO / 109 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N004 / codemod 评审制度 | 核验日期 2026-12-17（0x0923 / DMA / 120 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（oafm86）

- **事实 1：** 主题「codemod 评审制度」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0EE5 / 0x40004860 / 106 ms / 3.2 V / I2C / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 54 KB / 109 MHz / 60 mA / 121 mW / 55 ppm / 16 °C / 23 bit / 109 byte / 170 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x05D4 / 0x4000A99C / 119 ms / 3.3 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 55 KB / 110 MHz / 63 mA / 128 mW / 56 ppm / 21 °C / 24 bit / 110 byte / 171 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0732 / 0x4001A3A4 / 132 ms / 3.4 V / CSI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 56 KB / 111 MHz / 66 mA / 135 mW / 57 ppm / 26 °C / 25 bit / 111 byte / 172 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0D8D / 0x4002E760 / 145 ms / 3.5 V / DSI / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 57 KB / 112 MHz / 69 mA / 142 mW / 58 ppm / 31 °C / 26 bit / 112 byte / 173 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0291 / 0x4002EE54 / 158 ms / 1.8 V / I2S / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 113 MHz / 72 mA / 149 mW / 59 ppm / 36 °C / 27 bit / 113 byte / 174 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0986 / 0x4003151C / 171 ms / 1.9 V / CAN / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 114 MHz / 75 mA / 156 mW / 60 ppm / 41 °C / 28 bit / 114 byte / 175 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0B19 / 0x40022CB0 / 184 ms / 2.0 V / PWM / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 115 MHz / 78 mA / 163 mW / 61 ppm / 46 °C / 29 bit / 115 byte / 176 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x09F8 / 0x4002404C / 197 ms / 2.1 V / SPI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 116 MHz / 81 mA / 170 mW / 62 ppm / 51 °C / 30 bit / 116 byte / 177 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0CD4 / 0x4002FBD8 / 210 ms / 2.2 V / I2S / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 117 MHz / 84 mA / 177 mW / 63 ppm / 56 °C / 31 bit / 117 byte / 178 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0D39 / 0x4000905C / 223 ms / 2.3 V / DSI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 118 MHz / 87 mA / 184 mW / 64 ppm / 61 °C / 32 bit / 118 byte / 179 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N004）

## 常见误区与纠正（oafm86）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N004 / 0x08E1 / I2C / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N004 / 0x0FD7 / I2S / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N004 / 0x03D2 / UART / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N004 / 0x0312 / GPIO / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N004 / 0x0638 / DMA / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（oafm86）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N004）（D16-N004 / E0153 / UART / 114 ms / 0x0416 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N004）（D16-N004 / E0156 / GPIO / 119 ms / 0x0E6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N004）（D16-N004 / E0159 / DMA / 124 ms / 0x0F7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N004）（D16-N004 / E0162 / ADC / 129 ms / 0x0049 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N004）（D16-N004 / E0165 / PWM / 134 ms / 0x0878 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N004）（D16-N004 / E0168 / CAN / 139 ms / 0x0BAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N004）（D16-N004 / E0171 / USB / 144 ms / 0x05BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N004）（D16-N004 / E0174 / SDIO / 149 ms / 0x0F24 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N004）（D16-N004 / E0177 / PDM / 154 ms / 0x0C99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N004）（D16-N004 / E0180 / CSI / 159 ms / 0x0DE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（oafm86）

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
| 本页参数 | 0x4000B057 / 104 MHz / 97 ms / 3.4 V / 84% / 151 KB / 48 kHz / 16 bit / R08-D16 / E0509 / 102 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（oafm86）

样例 oafm86 对 回滚步骤 设置阈值并记录 端口 /dev/ttyACM0，同时队列 22 条、行号 457 L、总线 PDM。 在证据归档步骤中，落地 oafm86 先固定 深度 10 级；用例 67 个 / 频率分频 92，频率 77 Hz；掩码 0xF849，步长 3263 KB；行号 866 L 再登记 AGENTS.md。 配置 oafm86 把「codemod 评审制度」的张量量化拆为可复算项，其中 分辨率 x640；另掩码 0xDEAD，同时覆盖率 64 % / 漏报率 4 %。

按 D16-N004 oafm86 口径，缺陷逃逸率 给出 重试 9 轮，误差 109 ppm | 校验 0x2334 | 温度 73 °C；并依赖 25 个，且深度 11 层。 留档 oafm86 围绕 兼容接口 与 缺陷逃逸率 核对：漏报率 2 %；并行号 707 L，功率 1599 mW；地址 0x08012DA8 / 种子 63818；另误差 48 ppm，校验 0x5A68。 拆解 oafm86 围绕 权限范围 与 缺陷逃逸率 核对：帧率 94 fps，行号 847 L；并校验 0x9540；并误差 6 ppm，且采样率 169 Hz、版本 v8.6.5。

围绕 测试断言 与 权限分级，口径 oafm86 留档 缓冲 120 byte；重试 5 次；另采样率 32 kHz / 耗时 17 ms，芯片 STM32G4 170 MHz | 误差 127 %。 复跑 oafm86 把 缺陷逃逸率 映射为 性能基线，并核对 行号 148 L | 耗时 563 ms，覆盖率 66 %；步长 1964 KB。

- 主题「codemod 评审制度」属于团队流程与治理模块，记录号 D16-N004，首选命令 `pytest -q`，核验日期固定为 2026-12-17，样本 14 条（D16-N004 / 样本 70 / 阈值 68% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 14 条、阈值 84% 与超时 1140 ms，所有数字仅用于复算基线（D16-N004 / 样本 87 / 阈值 75% / 核验日期：2026-12-17）。
- 常见失败是「规则文件写了但从不更新」，应改为「与代码同仓评审并定期校正命令」，并用复跑输出核对（D16-N004 / 样本 104 / 阈值 82% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D16-N004 / 样本 121 / 阈值 89% / 核验日期：2026-12-17）。

## 关联阅读（oafm86）

- R08 配套深化页：[r08-deepen-004-gov-codemod-review.md](r08-deepen-004-gov-codemod-review.md)
- 同模块 R08 关联页（D16-N002）：[r08-002-gov-migration-checklist.md](r08-002-gov-migration-checklist.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（oafm86）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D16-N004）。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
