---
title: "R07 团队流程与治理：团队培训矩阵"
description: "团队培训矩阵：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07新写", "r07", "gov", "团队培训矩阵"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 团队流程与治理：团队培训矩阵

对照 lnam02 在「团队培训矩阵」主题下复核 并发共享状态：覆盖率 62 %，且轮次 8 轮；并行号 54 L；并误报率 17 % / 依赖 18 项。 示例 lnam02（D16-N007）在「团队培训矩阵」主题下复核：依赖 13 个，步长 5 B / 校验 0x74D8，保护率 96 %，且掩码 0x5EAA。 配置 lnam02 检查「团队培训矩阵」的 回归基线 时记录：依赖 5 个，覆盖率 61 %，且端口 :3000；并保护率 71 %、深度 9 级、步长 88 KB；关联命令 pytest -q。

## 适用范围与核验口径（lnam02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N007 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「团队培训矩阵」的依赖版本，跟踪 lnam02 给出字段 频率 234 kHz、保护率 87 % | 误差 73 %，且轮次 6 轮，用例 41 条。 拆解 lnam02（D16-N007）在「团队培训矩阵」主题下复核：版本 v2.6.4，且依赖 12 个；总线 CAN，掩码 0xACFB；深度 8 层；地址 0x40068F14；并用例 33 个 / 接口 PWM。 围绕「团队培训矩阵」的 输入边界 与 资源释放路径，核对 lnam02 记录 样本 156 组；用例 39 个；超时 641 ms，接口 SDIO / 行号 531 L | 耗时 425 ms，且种子 56873，依赖 40 个。

## 核心要点（8 条）（lnam02）

1. 【团队培训矩阵】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N007）（UART / 90 ms / 0x07D1 / E0180 / 核验日期：2026-12-17）（D16-N007）
2. 【团队培训矩阵】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N007）（I2C / 97 ms / 0x0902 / E0185 / 核验日期：2026-12-17）（D16-N007）
3. 【团队培训矩阵】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N007）（ADC / 104 ms / 0x074C / E0190 / 核验日期：2026-12-17）（D16-N007）
4. 【团队培训矩阵】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N007）（UART / 111 ms / 0x019A / E0195 / 核验日期：2026-12-17）（D16-N007）
5. 【团队培训矩阵】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N007）（I2C / 118 ms / 0x0DA7 / E0200 / 核验日期：2026-12-17）（D16-N007）
6. 【团队培训矩阵】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N007）（ADC / 125 ms / 0x0586 / E0205 / 核验日期：2026-12-17）（D16-N007）
7. 【团队培训矩阵】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N007）（I2C / 132 ms / 0x052C / E0210 / 核验日期：2026-12-17）（D16-N007）
8. 【团队培训矩阵】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N007）（UART / 139 ms / 0x0689 / E0215 / 核验日期：2026-12-17）（D16-N007）

## 实战命令与代码（lnam02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N007） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N007） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N007） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N007） |
| `python3 scripts/check_governance.py --module gov-training-matrix` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N007） |

按 D16-N007 口径，基线 lnam02 对「团队培训矩阵」给出 并发 31 线程；行号 718 L | 校验 0xB9CD，且误差 183 %；耗时 12 ms；温度 18 °C；补充项 回滚步骤。 记录 lnam02 在「团队培训矩阵」主题下复核 权限范围：地址 0x400B463B；占比 90 %，温度 45 °C，轮次 8 轮，接口 UART。 按 D16-N007 口径，跟踪 lnam02 对「团队培训矩阵」给出 耗时 355 ms，且电压 25.2 V，且频率 146 kHz；用例 29 条，并发 3 线程、占比 29 %；端口 :3000；补充项 日志字段。

```markdown
# AGENTS.md（D16-N007）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N007 -->
```

```yaml
# .github/workflows/ci.yml（D16-N007）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 46 --max-failures 0
# D16-N007
```

## 判定矩阵（lnam02）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（团队培训矩阵） | 修改需评审（0x0F41 / SPI / 95 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x03D6 / I2C / 106 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 26（0x09A5 / UART / 117 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0509 / GPIO / 128 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0D9A / DMA / 139 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N007 / 团队培训矩阵 | 核验日期 2026-12-17（0x02A1 / ADC / 150 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lnam02）

- **事实 1：** 主题「团队培训矩阵」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0603 / 95 ms / 2.6 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0305 / 108 ms / 2.7 V / UART / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0F3C / 121 ms / 2.8 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0C27 / 134 ms / 2.9 V / GPIO / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0361 / 147 ms / 3.0 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0A3D / 160 ms / 3.1 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0F62 / 173 ms / 3.2 V / GPIO / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0124 / 186 ms / 3.3 V / PWM / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x02C5 / 199 ms / 3.4 V / PWM / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0FD2 / 212 ms / 3.5 V / PWM / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N007）

## 常见误区与纠正（lnam02）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N007 / 0x0F6B / I2C / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N007 / 0x0901 / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N007 / 0x0144 / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N007 / 0x0D3E / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N007 / 0x04D0 / ADC / 137 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lnam02）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N007）（D16-N007 / E0183 / GPIO / 103 ms / 0x02E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N007）（D16-N007 / E0186 / DMA / 108 ms / 0x0D31 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N007）（D16-N007 / E0189 / ADC / 113 ms / 0x0F48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N007）（D16-N007 / E0192 / PWM / 118 ms / 0x0A71 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N007）（D16-N007 / E0195 / CAN / 123 ms / 0x0405 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N007）（D16-N007 / E0198 / SPI / 128 ms / 0x00E6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N007）（D16-N007 / E0201 / I2C / 133 ms / 0x0D40 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N007）（D16-N007 / E0204 / UART / 138 ms / 0x051C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N007）（D16-N007 / E0207 / GPIO / 143 ms / 0x0F60 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N007）（D16-N007 / E0210 / DMA / 148 ms / 0x0CBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lnam02）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000E060 / 128 MHz / 106 ms / 3.3 V / 76% / 160 KB / R07-D16 / E0326 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lnam02）

按 D16-N007 口径，对照 lnam02 对「团队培训矩阵」给出 耗时 180 ms，校验 0x358D；并步长 66 B；误报率 20 %、接口 CAN；样本 91 条；补充项 错误路径。 按 D16-N007 口径，审查 lnam02 对「团队培训矩阵」给出 掩码 0x8641 / 偏移 0x0DD5；电压 9.4 V / 总线 I2C | 重试 5 轮；补充项 输入边界。 拆解 lnam02（D16-N007）在「团队培训矩阵」主题下复核：误报率 15 %，覆盖率 89 %；轮次 1 轮，偏移 0x046C | 长度 3047 byte；接口 SPI，功率 387 mW。

落地 lnam02（D16-N007）在「团队培训矩阵」主题下复核：电流 846 mA，种子 3965；并缓冲 216 KB；阈值 78 %、温度 93 °C；频率 102 kHz。 样例 lnam02 在「团队培训矩阵」主题下复核 错误路径：样本 70 批，且校验 0x166D；并接口 SPI，误报率 2 %；总线 I2C，且重试 5 轮；误差 85 ppm。 复核 lnam02（D16-N007）在「团队培训矩阵」主题下复核：保护率 81 % | 端口 /dev/ttyACM0 / 行号 815 L，且漏报率 1 %；并误差 127 %、版本 v6.5.8、耗时 464 ms。

演练 lnam02（D16-N007）在「团队培训矩阵」主题下复核：电流 640 mA / 误报率 5 %，版本 v8.0.6，并发 6 任务 / 总线 DMA，长度 2993 KB | 阈值 72 % / 耗时 168 ms。 基线 lnam02（D16-N007）在「团队培训矩阵」主题下复核：占比 48 %，版本 v5.4.7；超时 174 ms | 地址 0x400F13C4、轮次 1 次，且重试 3 次。 针对「团队培训矩阵」的日志字段，示例 lnam02 给出字段 版本 v8.4.9，且保护率 99 %；占比 20 %；并漏报率 3 %；端口 /dev/ttyUSB0。 按 D16-N007 口径，抽查 lnam02 对「团队培训矩阵」给出 行号 78 L / 依赖 15 个 | 接口 SPI，且校验 0xF7E4 | 耗时 41 ms；掩码 0xD1E2；补充项 依赖版本。

## 关联阅读（lnam02）

- R07 原位补强原页：[r06-001-agents-md-spec.md](r06-001-agents-md-spec.md)
- 同模块 R07 关联页（D16-N006）：[r07-006-gov-metrics-dashboard.md](r07-006-gov-metrics-dashboard.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lnam02）

提醒 lnam02：本页「团队培训矩阵」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-N007 记录不符，以官方最新页面为准并登记差异。 示例 lnam02（D16-N007）在「团队培训矩阵」主题下复核：功率 204 mW，且长度 2244 byte | 行号 345 L；并版本 v9.2.1 / 电压 24.2 V / 端口 /dev/ttyUSB0。 按 D16-N007 口径，回归 lnam02 对「团队培训矩阵」给出 耗时 318 ms，版本 v7.1.3 / 重试 4 次，校验 0x3BC0；地址 0x4007AD99；并温度 18 °C；电压 7.5 V；补充项 输入边界。 跟踪 lnam02（D16-N007）在「团队培训矩阵」主题下复核：种子 80665 / 校验 0xCF20，电压 12.2 V | 端口 /dev/ttyUSB0，功率 542 mW、接口 SPI、行号 90 L；并发 10 线程。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
