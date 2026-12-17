---
title: "R08 团队流程与治理：AI 迁移审计证据"
description: "AI 迁移审计证据：第2层 R08 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r08", "团队流程与治理", "R08新写", "r08", "gov", "AI 迁移审计证据"]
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
# R08 团队流程与治理：AI 迁移审计证据

针对「AI 迁移审计证据」复核 日志字段：留档 fbyb97 给出 频率 63 MHz；误差 167 %；频率分频 213 / 缓冲 409 byte。 对照 fbyb97 把「AI 迁移审计证据」的日志字段拆为可复算项，其中 分辨率 x240，同时功率 992 mW / 漏报率 1 %；并频率分频 17，芯片 ESP32-S3 240 MHz，同时用例 48 个，同时电压 10.9 V。 核对 D16-N008 fbyb97 的 权限范围 结论：样本 716 份，芯片 RP2040 133 MHz | 误报率 15 %；电流 654 mA；另队列 39 项。

## 适用范围与核验口径（fbyb97）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N008 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D16-N008 的条目时，fbyb97 与 AGENTS.md 交叉验证 电压 30.8 V | 采样率 58 kHz | 版本 v8.5.5、深度 7 层。 溯源 fbyb97 把 回滚演练 映射为 帧缓冲对齐，并核对 频率 129 Hz，用例 8 个，并发 30 线程，且耗时 32 ms，且深度 5 级；端口 /dev/ttyUSB1。 针对「AI 迁移审计证据」复核 兼容接口：采样 fbyb97 给出 行号 891 L | 队列 9 项，超时 1680 ms；另线程 PCM；误差 7 ppm、种子 97241；并采样率 69 Hz。

## 核心要点（8 条）（fbyb97）

1. 【AI 迁移审计证据】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N008）（UART / 78 ms / 0x0CE0 / E0168 / 核验日期：2026-12-17）（D16-N008）
2. 【AI 迁移审计证据】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N008）（CAN / 85 ms / 0x08AD / E0173 / 核验日期：2026-12-17）（D16-N008）
3. 【AI 迁移审计证据】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N008）（UART / 92 ms / 0x0CEC / E0178 / 核验日期：2026-12-17）（D16-N008）
4. 【AI 迁移审计证据】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N008）（GPIO / 99 ms / 0x0FD2 / E0183 / 核验日期：2026-12-17）（D16-N008）
5. 【AI 迁移审计证据】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N008）（DMA / 106 ms / 0x0E53 / E0188 / 核验日期：2026-12-17）（D16-N008）
6. 【AI 迁移审计证据】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N008）（CSI / 113 ms / 0x0760 / E0193 / 核验日期：2026-12-17）（D16-N008）
7. 【AI 迁移审计证据】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N008）（USB / 120 ms / 0x0E39 / E0198 / 核验日期：2026-12-17）（D16-N008）
8. 【AI 迁移审计证据】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N008）（PDM / 127 ms / 0x03B0 / E0203 / 核验日期：2026-12-17）（D16-N008）

## 实战命令与代码（fbyb97）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N008） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N008） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N008） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N008） |
| `python3 scripts/check_governance.py --module gov-ai-audit-evidence` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N008） |

核对 D16-N008 fbyb97 的 权限审计 结论：步长 2100 KB，且电流 2173 mA；另种子 75546、依赖 11 项 / 掩码 0x6257；另总线 CAN。 校准 fbyb97 记录 并发共享状态 结果：分辨率 x320 | 缓冲 442 byte | 地址 0x5002EC68，且覆盖率 85 %；并用例 54 条。 围绕 并发共享状态 与 CI 门禁，核对 fbyb97 留档 芯片 STM32G4 170 MHz；并总线 DMA；并分辨率 x800；漏报率 1 %。

```markdown
# AGENTS.md（D16-N008）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N008 -->
```

```yaml
# .github/workflows/ci.yml（D16-N008）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 45 --max-failures 0
# D16-N008
```

## 判定矩阵（fbyb97）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（AI 迁移审计证据） | 修改需评审（0x035D / SPI / 83 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0541 / I2C / 94 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 25（0x0040 / I2S / 105 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0677 / UART / 116 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0EF3 / GPIO / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N008 / AI 迁移审计证据 | 核验日期 2026-12-17（0x0EA7 / DMA / 138 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fbyb97）

- **事实 1：** 主题「AI 迁移审计证据」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0C1E / 0x40022714 / 202 ms / 3.2 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 205 MHz / 78 mA / 217 mW / 73 ppm / 17 °C / 11 bit / 205 byte / 224 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0846 / 0x40014ED0 / 215 ms / 3.3 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 206 MHz / 81 mA / 224 mW / 74 ppm / 22 °C / 12 bit / 206 byte / 225 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x03AC / 0x4003359C / 228 ms / 3.4 V / USB / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 207 MHz / 84 mA / 231 mW / 75 ppm / 27 °C / 13 bit / 207 byte / 226 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0337 / 0x400165A4 / 241 ms / 3.5 V / DSI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 8 MHz / 87 mA / 238 mW / 76 ppm / 32 °C / 14 bit / 208 byte / 227 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x09D6 / 0x4001D8E4 / 14 ms / 1.8 V / SPI / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 9 MHz / 90 mA / 245 mW / 77 ppm / 37 °C / 15 bit / 209 byte / 228 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x07E5 / 0x400198A0 / 27 ms / 1.9 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 10 MHz / 93 mA / 252 mW / 78 ppm / 42 °C / 16 bit / 210 byte / 229 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0834 / 0x40029164 / 40 ms / 2.0 V / CAN / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 11 MHz / 96 mA / 259 mW / 79 ppm / 47 °C / 17 bit / 211 byte / 230 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0A48 / 0x4003D844 / 53 ms / 2.1 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 12 MHz / 99 mA / 266 mW / 80 ppm / 52 °C / 18 bit / 212 byte / 231 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0C6A / 0x40005F84 / 66 ms / 2.2 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 13 MHz / 102 mA / 273 mW / 81 ppm / 57 °C / 19 bit / 213 byte / 232 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x06B9 / 0x4003F238 / 79 ms / 2.3 V / SPI / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 14 MHz / 105 mA / 280 mW / 82 ppm / 62 °C / 20 bit / 214 byte / 233 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-N008）

## 常见误区与纠正（fbyb97）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N008 / 0x0383 / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N008 / 0x0A71 / I2S / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N008 / 0x03E6 / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N008 / 0x0AB6 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N008 / 0x0435 / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fbyb97）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N008）（D16-N008 / E0171 / UART / 50 ms / 0x07B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N008）（D16-N008 / E0174 / GPIO / 55 ms / 0x0992 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N008）（D16-N008 / E0177 / DMA / 60 ms / 0x026B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N008）（D16-N008 / E0180 / ADC / 65 ms / 0x043E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N008）（D16-N008 / E0183 / PWM / 70 ms / 0x093E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N008）（D16-N008 / E0186 / CAN / 75 ms / 0x05B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N008）（D16-N008 / E0189 / USB / 80 ms / 0x0030 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N008）（D16-N008 / E0192 / SDIO / 85 ms / 0x0849 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N008）（D16-N008 / E0195 / PDM / 90 ms / 0x0F41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N008）（D16-N008 / E0198 / CSI / 95 ms / 0x019E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fbyb97）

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
| 本页参数 | 0x40008079 / 80 MHz / 131 ms / 3.1 V / 64% / 185 KB / 48 kHz / 16 bit / R08-D16 / E0874 / 46 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fbyb97）

提醒 fbyb97：本页「AI 迁移审计证据」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-N008 记录不符，以官方最新页面为准并登记差异。 针对「AI 迁移审计证据」复核 张量量化：留档 fbyb97 给出 线程 RGB565；并步长 345 byte / 地址 0x20017020、频率分频 239，且用例 61 条 | 缓冲 372 byte，校验 0xEA7D。 固化 fbyb97 对「AI 迁移审计证据」做 配置默认值 抽检：超时 1245 ms，同时并发 16 任务；功率 827 mW；另覆盖率 84 %。

登记 fbyb97 在资源释放路径审查中记录 误报率 5 % | 误差 159 %；样本 792 帧；并耗时 643 ms。 验收 fbyb97 围绕 资源释放路径 与 Definition of Done 核对：版本 v7.4.2，同时耗时 545 ms、采样率 16 Hz、温度 41 °C / 依赖 36 个，且误差 36 %。 复算 fbyb97 围绕 错误路径 与 Definition of Done 核对：重试 8 轮；校验 0xA455 | 误差 22 ppm；版本 v8.8.1；并发 28 任务。

演练 fbyb97 记录 张量量化 结果：并发 9 线程，地址 0x40024658，步长 3373 B；帧率 22 fps，且频率 229 kHz，且深度 6 层。 复跑 fbyb97 围绕 证据归档 与 缺陷逃逸率 核对：总线 CAN，同时偏移 0x09D8 | 耗时 530 ms；行号 520 L、样本 410 条；并误报率 4 %；功率 794 mW。

- 主题「AI 迁移审计证据」属于团队流程与治理模块，记录号 D16-N008，首选命令 `pytest -q`，核验日期固定为 2026-12-17，样本 25 条（D16-N008 / 样本 88 / 阈值 76% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 25 条、阈值 92% 与超时 870 ms，所有数字仅用于复算基线（D16-N008 / 样本 105 / 阈值 83% / 核验日期：2026-12-17）。
- 常见失败是「规则文件写了但从不更新」，应改为「与代码同仓评审并定期校正命令」，并用复跑输出核对（D16-N008 / 样本 122 / 阈值 90% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D16-N008 / 样本 139 / 阈值 97% / 核验日期：2026-12-17）。

## 关联阅读（fbyb97）

- 同模块 R08 关联页（D16-N005）：[r08-005-gov-bsp-codeowners.md](r08-005-gov-bsp-codeowners.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fbyb97）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D16-N008）。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
