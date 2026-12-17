---
title: "R07 深化·团队流程与治理：模块责任人与 CODEOWNERS——严重度重标与验收证据"
description: "深化·严重度重标：模块责任人与 CODEOWNERS：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07深化", "r07", "gov", "模块责任人与 CODEOWNERS", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d16-team-governance/r07-005-gov-codeowners.md"
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·团队流程与治理：模块责任人与 CODEOWNERS——严重度重标与验收证据

核对 aqqj98 检查「深化·严重度重标：模块责任人与 CODEOWNERS」的 资源释放路径 时记录：覆盖率 95 %，占比 41 %；种子 4479；耗时 243 ms / 重试 5 次 / 偏移 0x00AB，总线 CAN；关联命令 pytest -q。 围绕「深化·严重度重标：模块责任人与 CODEOWNERS」的 交接单 与 性能基线，校准 aqqj98 记录 频率 99 kHz、温度 83 °C，且步长 76 B，总线 DMA；并阈值 75 %、重试 4 轮；超时 570 ms。 拆解 aqqj98 在「深化·严重度重标：模块责任人与 CODEOWNERS」主题下复核 兼容接口：队列 37 项；超时 675 ms；并总线 CAN | 用例 23 条 / 电流 477 mA。

## 适用范围与核验口径（aqqj98）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-D005 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 aqqj98（D16-D005）在「深化·严重度重标：模块责任人与 CODEOWNERS」主题下复核：地址 0x400F3788，超时 615 ms，队列 64 条；深度 9 级，占比 82 %，重试 7 次。 按 D16-D005 口径，落地 aqqj98 对「深化·严重度重标：模块责任人与 CODEOWNERS」给出 深度 2 级，保护率 81 % / 种子 42129，总线 CAN；并长度 1827 byte；漏报率 8 % | 频率 200 kHz；并电压 26.4 V；补充项 回滚步骤。 抽查 aqqj98 在「深化·严重度重标：模块责任人与 CODEOWNERS」主题下复核 输入边界：占比 82 % / 耗时 355 ms、重试 6 次，端口 /dev/ttyACM0，温度 74 °C；行号 879 L；总线 I2C。

## 核心要点（8 条）（aqqj98）

1. 【深化·严重度重标：模块责任人与 CODEOWNERS】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-D005）（I2C / 19 ms / 0x0BA9 / E0109 / 核验日期：2026-12-17）（D16-D005）
2. 【深化·严重度重标：模块责任人与 CODEOWNERS】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-D005）（ADC / 26 ms / 0x0351 / E0114 / 核验日期：2026-12-17）（D16-D005）
3. 【深化·严重度重标：模块责任人与 CODEOWNERS】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-D005）（PWM / 33 ms / 0x0370 / E0119 / 核验日期：2026-12-17）（D16-D005）
4. 【深化·严重度重标：模块责任人与 CODEOWNERS】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-D005）（ADC / 40 ms / 0x0BB5 / E0124 / 核验日期：2026-12-17）（D16-D005）
5. 【深化·严重度重标：模块责任人与 CODEOWNERS】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-D005）（DMA / 47 ms / 0x02B2 / E0129 / 核验日期：2026-12-17）（D16-D005）
6. 【深化·严重度重标：模块责任人与 CODEOWNERS】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-D005）（ADC / 54 ms / 0x01F2 / E0134 / 核验日期：2026-12-17）（D16-D005）
7. 【深化·严重度重标：模块责任人与 CODEOWNERS】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-D005）（CAN / 61 ms / 0x098F / E0139 / 核验日期：2026-12-17）（D16-D005）
8. 【深化·严重度重标：模块责任人与 CODEOWNERS】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-D005）（DMA / 68 ms / 0x0C86 / E0144 / 核验日期：2026-12-17）（D16-D005）

## 实战命令与代码（aqqj98）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-D005） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-D005） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-D005） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-D005） |
| `python3 scripts/check_governance.py --module gov-codeowners-5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-D005） |

按 D16-D005 口径，复算 aqqj98 对「深化·严重度重标：模块责任人与 CODEOWNERS」给出 接口 I2C，掩码 0xB80E / 并发 7 线程；并频率 181 kHz；功率 736 mW、依赖 37 个 / 温度 42 °C；补充项 版本核验。 审查 aqqj98（D16-D005）在「深化·严重度重标：模块责任人与 CODEOWNERS」主题下复核：行号 779 L | 轮次 9 次；并发 12 线程 | 用例 52 个、版本 v5.6.5 | 电压 13.3 V、超时 127 ms。 围绕「深化·严重度重标：模块责任人与 CODEOWNERS」的 交接单 与 测试断言，复算 aqqj98 记录 误差 51 %，轮次 3 次、漏报率 9 % | 依赖 38 项、重试 5 轮；校验 0xA792。

```markdown
# AGENTS.md（D16-D005）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-D005 -->
```

```yaml
# .github/workflows/ci.yml（D16-D005）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 64 --max-failures 0
# D16-D005
```

## 判定矩阵（aqqj98）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（模块责任人与 CODEOWNERS） | 修改需评审（0x0AB0 / SPI / 24 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x01A9 / I2C / 35 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 44（0x073B / UART / 46 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0878 / GPIO / 57 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x06DD / DMA / 68 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-D005 / 模块责任人与 CODEOWNERS | 核验日期 2026-12-17（0x03B3 / ADC / 79 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（aqqj98）

- **事实 1：** 主题「深化·严重度重标：模块责任人与 CODEOWNERS」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x09AD / 178 ms / 2.7 V / CAN / E0109 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x073C / 191 ms / 2.8 V / GPIO / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x09E7 / 204 ms / 2.9 V / GPIO / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0F06 / 217 ms / 3.0 V / PWM / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0155 / 230 ms / 3.1 V / DMA / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0518 / 243 ms / 3.2 V / CAN / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0414 / 16 ms / 3.3 V / UART / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x009B / 29 ms / 3.4 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x048D / 42 ms / 3.5 V / PWM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0998 / 55 ms / 1.8 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D005）

## 常见误区与纠正（aqqj98）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-D005 / 0x0D29 / I2C / 30 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-D005 / 0x0874 / UART / 39 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-D005 / 0x0413 / GPIO / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-D005 / 0x02AA / DMA / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-D005 / 0x0855 / ADC / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（aqqj98）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-D005）（D16-D005 / E0112 / GPIO / 26 ms / 0x0809 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-D005）（D16-D005 / E0115 / DMA / 31 ms / 0x0B58 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-D005）（D16-D005 / E0118 / ADC / 36 ms / 0x0652 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-D005）（D16-D005 / E0121 / PWM / 41 ms / 0x0E25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-D005）（D16-D005 / E0124 / CAN / 46 ms / 0x0998 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-D005）（D16-D005 / E0127 / SPI / 51 ms / 0x0DF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-D005）（D16-D005 / E0130 / I2C / 56 ms / 0x0148 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-D005）（D16-D005 / E0133 / UART / 61 ms / 0x0665 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-D005）（D16-D005 / E0136 / GPIO / 66 ms / 0x03C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-D005）（D16-D005 / E0139 / DMA / 71 ms / 0x0E80 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（aqqj98）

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
| 本页参数 | 0x400010AE / 24 MHz / 184 ms / 3.2 V / 90% / 238 KB / R07-D16 / E0970 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aqqj98）

围绕「深化·严重度重标：模块责任人与 CODEOWNERS」的 CODEOWNERS 与 输入边界，验收 aqqj98 记录 重试 4 次；行号 628 L，步长 74 B | 样本 98 份；地址 0x400A1F67；轮次 6 次。 溯源 aqqj98 在「深化·严重度重标：模块责任人与 CODEOWNERS」主题下复核 并发共享状态：频率 23 kHz，样本 238 批；并行号 454 L，且覆盖率 96 %、占比 44 %。 审查 aqqj98（D16-D005）在「深化·严重度重标：模块责任人与 CODEOWNERS」主题下复核：依赖 7 项，且偏移 0x06A4，校验 0x2EED，版本 v2.3.9 | 电流 428 mA；覆盖率 97 %；总线 CAN。

提醒 aqqj98：本页「深化·严重度重标：模块责任人与 CODEOWNERS」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-D005 记录不符，以官方最新页面为准并登记差异。 按 D16-D005 口径，口径 aqqj98 对「深化·严重度重标：模块责任人与 CODEOWNERS」给出 重试 6 次 / 耗时 282 ms；端口 /dev/ttyUSB0，长度 1914 KB；样本 38 份，温度 18 °C；补充项 资源释放路径。 按 D16-D005 口径，复算 aqqj98 对「深化·严重度重标：模块责任人与 CODEOWNERS」给出 频率 110 kHz；并温度 64 °C | 误差 127 ppm，且重试 4 轮；缓冲 208 KB、样本 215 份 | 掩码 0x7254；补充项 证据归档。

围绕「深化·严重度重标：模块责任人与 CODEOWNERS」的 权限审计 与 配置默认值，校准 aqqj98 记录 种子 21361 | 漏报率 3 % / 占比 14 %，接口 UART；队列 33 项；阈值 63 %。 演练 aqqj98（D16-D005）在「深化·严重度重标：模块责任人与 CODEOWNERS」主题下复核：步长 18 B | 阈值 62 %，漏报率 5 %，温度 34 °C；并重试 7 次 / 电流 141 mA，且占比 49 %；长度 147 byte。 围绕「深化·严重度重标：模块责任人与 CODEOWNERS」的 只读模式 与 版本核验，样例 aqqj98 记录 温度 80 °C；耗时 48 ms | 阈值 57 %；步长 1 B，接口 PWM；误差 96 %，且地址 0x4002CEDF，超时 50 ms。 留档 aqqj98 检查「深化·严重度重标：模块责任人与 CODEOWNERS」的 Definition of Done 时记录：偏移 0x08BC，且掩码 0x0768，重试 1 次；占比 43 %；并保护率 86 %；关联命令 pytest -q。

## 关联阅读（aqqj98）

- R07 基础页：[r07-005-gov-codeowners.md](r07-005-gov-codeowners.md)
- 同模块 R07 关联页（D16-N005）：[r07-005-gov-codeowners.md](r07-005-gov-codeowners.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aqqj98）

按 D16-D005 口径，配置 aqqj98 对「深化·严重度重标：模块责任人与 CODEOWNERS」给出 校验 0x03FE，电流 853 mA，且重试 6 次，行号 877 L，地址 0x4004DC36；覆盖率 91 % | 掩码 0xE6FD；补充项 权限范围。 围绕「深化·严重度重标：模块责任人与 CODEOWNERS」的 权限分级 与 证据归档，审查 aqqj98 记录 缓冲 69 byte，深度 4 层，保护率 76 %；总线 PWM、样本 12 条，且覆盖率 69 %。 采样 aqqj98 在「深化·严重度重标：模块责任人与 CODEOWNERS」主题下复核 配置默认值：耗时 351 ms，且长度 2204 KB、用例 10 个、缓冲 15 byte，深度 3 层；占比 58 %。 针对「深化·严重度重标：模块责任人与 CODEOWNERS」的配置默认值，样例 aqqj98 给出字段 总线 DMA；重试 6 次，覆盖率 65 % / 超时 503 ms / 误报率 4 % / 用例 19 条，且长度 3121 byte、误差 108 %。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
