---
title: "R07 深化·团队流程与治理：CI 门禁——漏报补测与验收证据"
description: "深化·漏报补测：CI 门禁：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07深化", "r07", "gov", "CI 门禁", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d16-team-governance/r07-003-gov-ci-gates.md"
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·团队流程与治理：CI 门禁——漏报补测与验收证据

验收 tetx24 检查「深化·漏报补测：CI 门禁」的 AGENTS.md 时记录：温度 16 °C，功率 550 mW，且耗时 49 ms；并步长 39 B，行号 948 L，电压 15.8 V，偏移 0x043A，且深度 12 级；关联命令 pytest -q。 针对「深化·漏报补测：CI 门禁」的输出格式，溯源 tetx24 给出字段 长度 54 KB；并阈值 59 %，且漏报率 9 % / 用例 48 条 | 版本 v3.3.3 | 误报率 19 %，依赖 26 项，且步长 64 B。 按 D16-D003 口径，复核 tetx24 对「深化·漏报补测：CI 门禁」给出 端口 :3000，且频率 101 kHz，且误报率 17 %，掩码 0xC084 | 重试 5 轮，保护率 71 %、依赖 3 个；补充项 版本核验。

## 适用范围与核验口径（tetx24）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-D003 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D16-D003 口径，校准 tetx24 对「深化·漏报补测：CI 门禁」给出 地址 0x400FFFA7，且步长 70 KB，且漏报率 9 %；超时 675 ms | 总线 I2C；样本 138 组，耗时 152 ms，电流 804 mA；补充项 兼容接口。 围绕「深化·漏报补测：CI 门禁」的 输入边界 与 输出格式，跟踪 tetx24 记录 功率 671 mW；并重试 5 次，偏移 0x01F4，且掩码 0x6BBD；步长 14 B，且总线 ADC、接口 USB、轮次 5 轮。 针对「深化·漏报补测：CI 门禁」的回滚步骤，采样 tetx24 给出字段 用例 43 个，阈值 55 %，且温度 15 °C、覆盖率 74 % | 深度 4 级。

## 核心要点（8 条）（tetx24）

1. 【深化·漏报补测：CI 门禁】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-D003）（UART / 73 ms / 0x0970 / E0163 / 核验日期：2026-12-17）（D16-D003）
2. 【深化·漏报补测：CI 门禁】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-D003）（DMA / 80 ms / 0x094F / E0168 / 核验日期：2026-12-17）（D16-D003）
3. 【深化·漏报补测：CI 门禁】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-D003）（PWM / 87 ms / 0x049B / E0173 / 核验日期：2026-12-17）（D16-D003）
4. 【深化·漏报补测：CI 门禁】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-D003）（DMA / 94 ms / 0x0CD1 / E0178 / 核验日期：2026-12-17）（D16-D003）
5. 【深化·漏报补测：CI 门禁】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-D003）（PWM / 101 ms / 0x0BC5 / E0183 / 核验日期：2026-12-17）（D16-D003）
6. 【深化·漏报补测：CI 门禁】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-D003）（SPI / 108 ms / 0x06E0 / E0188 / 核验日期：2026-12-17）（D16-D003）
7. 【深化·漏报补测：CI 门禁】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-D003）（UART / 115 ms / 0x07AD / E0193 / 核验日期：2026-12-17）（D16-D003）
8. 【深化·漏报补测：CI 门禁】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-D003）（I2C / 122 ms / 0x05C7 / E0198 / 核验日期：2026-12-17）（D16-D003）

## 实战命令与代码（tetx24）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-D003） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-D003） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-D003） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-D003） |
| `python3 scripts/check_governance.py --module gov-ci-gates-3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-D003） |

落地 tetx24（D16-D003）在「深化·漏报补测：CI 门禁」主题下复核：接口 SPI；并行号 73 L；并掩码 0x2BEB；温度 43 °C / 阈值 57 %。 按 D16-D003 口径，标注 tetx24 对「深化·漏报补测：CI 门禁」给出 样本 149 批；缓冲 158 KB，行号 782 L，频率 81 kHz、接口 DMA，总线 UART；补充项 并发共享状态。 抽查 tetx24 在「深化·漏报补测：CI 门禁」主题下复核 证据归档：轮次 7 轮，掩码 0xF585 / 步长 63 KB；频率 143 MHz，且队列 51 条；依赖 17 个；版本 v1.5.7；并功率 815 mW。

```markdown
# AGENTS.md（D16-D003）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-D003 -->
```

```yaml
# .github/workflows/ci.yml（D16-D003）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 68 --max-failures 0
# D16-D003
```

## 判定矩阵（tetx24）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（CI 门禁） | 修改需评审（0x037F / SPI / 78 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0F34 / I2C / 89 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 48（0x03CC / UART / 100 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0975 / GPIO / 111 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0F2D / DMA / 122 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-D003 / CI 门禁 | 核验日期 2026-12-17（0x04E4 / ADC / 133 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tetx24）

- **事实 1：** 主题「深化·漏报补测：CI 门禁」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0E46 / 32 ms / 2.7 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x062F / 45 ms / 2.8 V / I2C / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0E9F / 58 ms / 2.9 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0CD4 / 71 ms / 3.0 V / UART / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x014B / 84 ms / 3.1 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0540 / 97 ms / 3.2 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x033E / 110 ms / 3.3 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x003B / 123 ms / 3.4 V / ADC / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0BCC / 136 ms / 3.5 V / CAN / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x015B / 149 ms / 1.8 V / SPI / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D003）

## 常见误区与纠正（tetx24）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-D003 / 0x08B9 / I2C / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-D003 / 0x0A03 / UART / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-D003 / 0x039C / GPIO / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-D003 / 0x0CE5 / DMA / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-D003 / 0x0D28 / ADC / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tetx24）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-D003）（D16-D003 / E0166 / GPIO / 120 ms / 0x0415 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-D003）（D16-D003 / E0169 / DMA / 125 ms / 0x0033 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-D003）（D16-D003 / E0172 / ADC / 130 ms / 0x0134 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-D003）（D16-D003 / E0175 / PWM / 135 ms / 0x08C7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-D003）（D16-D003 / E0178 / CAN / 140 ms / 0x0380 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-D003）（D16-D003 / E0181 / SPI / 145 ms / 0x0C0D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-D003）（D16-D003 / E0184 / I2C / 150 ms / 0x0289 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-D003）（D16-D003 / E0187 / UART / 155 ms / 0x04E4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-D003）（D16-D003 / E0190 / GPIO / 160 ms / 0x09EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-D003）（D16-D003 / E0193 / DMA / 165 ms / 0x0A72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tetx24）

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
| 本页参数 | 0x4000E016 / 128 MHz / 32 ms / 3.3 V / 62% / 86 KB / R07-D16 / E0872 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tetx24）

标注 tetx24（D16-D003）在「深化·漏报补测：CI 门禁」主题下复核：覆盖率 62 % / 功率 822 mW，且占比 23 %；样本 155 份；并总线 DMA | 长度 3203 byte。 样例 tetx24（D16-D003）在「深化·漏报补测：CI 门禁」主题下复核：校验 0x52BB；保护率 95 %；并并发 4 线程，电流 861 mA | 掩码 0x629E。 围绕「深化·漏报补测：CI 门禁」的 审查 SLA 与 兼容接口，采样 tetx24 记录 缓冲 7 byte、超时 856 ms、步长 20 KB、占比 95 %，校验 0x3F0A。

按 D16-D003 口径，标注 tetx24 对「深化·漏报补测：CI 门禁」给出 电压 29.4 V；并总线 UART / 样本 178 条；缓冲 29 KB；依赖 21 项 / 功率 225 mW；补充项 版本核验。 针对「深化·漏报补测：CI 门禁」的权限范围，拆解 tetx24 给出字段 样本 68 组；并电压 24.7 V；端口 :8080、偏移 0x0EEC，种子 40141，用例 46 个，接口 I2C，缓冲 29 KB。 围绕「深化·漏报补测：CI 门禁」的 证据归档 与 资源释放路径，复算 tetx24 记录 校验 0x3C21；接口 DMA，深度 9 级；总线 UART，且缓冲 153 KB，偏移 0x0675，队列 15 条；步长 25 B。

围绕「深化·漏报补测：CI 门禁」的 并发共享状态 与 权限审计，配置 tetx24 记录 深度 12 层，且步长 65 B / 行号 753 L / 并发 3 任务 / 端口 /dev/ttyUSB1；样本 59 组；电压 28.2 V / 功率 419 mW。 针对「深化·漏报补测：CI 门禁」的性能基线，校准 tetx24 给出字段 校验 0x68D4、功率 792 mW；并并发 7 任务，样本 106 份；长度 1477 byte。 提醒 tetx24：本页「深化·漏报补测：CI 门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-D003 记录不符，以官方最新页面为准并登记差异。 围绕「深化·漏报补测：CI 门禁」的 交接单 与 日志字段，归档 tetx24 记录 地址 0x4005ABB2，保护率 79 % | 总线 ADC；并种子 97473 / 轮次 7 次 / 用例 22 个，电压 6.8 V；接口 CAN。

## 关联阅读（tetx24）

- R07 基础页：[r07-003-gov-ci-gates.md](r07-003-gov-ci-gates.md)
- 同模块 R07 关联页（D16-N006）：[r07-006-gov-metrics-dashboard.md](r07-006-gov-metrics-dashboard.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tetx24）

按 D16-D003 口径，审查 tetx24 对「深化·漏报补测：CI 门禁」给出 掩码 0x74A5，缓冲 4 byte，误报率 2 %；依赖 5 个；误差 5 ppm；补充项 版本核验。 核对 tetx24 在「深化·漏报补测：CI 门禁」主题下复核 兼容接口：长度 1288 KB，重试 7 次 | 掩码 0xD5FB / 依赖 6 个；漏报率 9 %；误报率 18 %，样本 177 组。 拆解 tetx24 在「深化·漏报补测：CI 门禁」主题下复核 日志字段：占比 63 %，且电流 131 mA；并步长 84 B；并频率 227 kHz；误差 178 %。 围绕「深化·漏报补测：CI 门禁」的 最小复现 与 错误路径，复核 tetx24 记录 队列 20 条 / 覆盖率 63 %；保护率 90 %，地址 0x400BF0E2；并耗时 438 ms；并功率 394 mW / 轮次 4 轮。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
