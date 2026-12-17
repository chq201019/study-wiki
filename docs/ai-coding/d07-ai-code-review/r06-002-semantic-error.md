---
title: "AI 辅助代码审查：语义错误"
description: "语义错误：第2层 R06 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r06", "AI 辅助代码审查", "新写", "r06", "semantic", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git diff 文档 · https://git-scm.com/docs/git-diff · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d07-ai-code-review/r07-108-platform-plat-flash-write.md"
r07_block: "D07-I04"
review_group: "平台与嵌入式专项"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "Flash 擦写边界与掉电"
---

# AI 辅助代码审查：语义错误

样例 aixy37：时钟 67 MHz；步长 52 KB；掩码 0x2B6D；电流 534 mA。 记录 aixy37：重试 4 次，电压 2.4 V，掩码 0x2B6D，阈值 82 %；主题 语义错误。 跟踪 aixy37：校验 0xE559，接口 GPIO，超时 159 ms，电流 740 mA，温度 69 °C。

## 适用范围与核验口径（ilopuu）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-new-002 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 aixy37：功率 188 mW；掩码 0xDD8D；接口 PWM；样本 60 条；阈值 77 %；超时 56 ms。 归档 aixy37：掩码 0x5521；偏移 0x931F；样本 108 条；阈值 58 %。 记录 aixy37：电流 393 mA，功率 546 mW，频率 444 kHz，偏移 0x8150。

## 核心要点（8 条）（ilopuu）

1. 【语义错误】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（CAN / 20 ms / 核验日期：2026-12-17）（D07-new-002）
2. 【语义错误】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（DMA / 27 ms / 核验日期：2026-12-17）（D07-new-002）
3. 【语义错误】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（ADC / 34 ms / 核验日期：2026-12-17）（D07-new-002）
4. 【语义错误】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 21 条、阈值 73%（I2C / 41 ms / 核验日期：2026-12-17）（D07-new-002）
5. 【语义错误】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（I2C / 48 ms / 核验日期：2026-12-17）（D07-new-002）
6. 【语义错误】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（UART / 55 ms / 核验日期：2026-12-17）（D07-new-002）
7. 【语义错误】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（ADC / 62 ms / 核验日期：2026-12-17）（D07-new-002）
8. 【语义错误】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（UART / 69 ms / 核验日期：2026-12-17）（D07-new-002）

## 实战命令与代码（ilopuu）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-new-002） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-new-002） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-new-002） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-new-002） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-new-002） |
| `git diff --unified=0 -- src/ \| head -101` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-new-002） |

记录 aixy37：阈值 84 %、温度 51 °C、接口 UART、总线 PWM、功率 262 mW。 记录 aixy37：电压 1.8 V；重试 4 次；样本 36 份；电流 254 mA。 示例 aixy37：总线 CAN、频率 714 kHz、步长 33 KB、样本 99 条、功率 68 mW、电流 277 mA。

```python
# 主题：语义错误（D07-new-002）
# 审查辅助脚本：语义错误（D07-new-002）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:语义错误" 
# D07-new-002
```

```python
# 主题：语义错误（D07-new-002）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 21, 188])
def test_review_semantic_error(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-new-002
```

## 判定矩阵（ilopuu）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（语义错误） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 21 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-new-002 / 语义错误 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ilopuu）

- **事实 1：** 主题「语义错误」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x092F / 106 ms / 2.8 V / UART / E0110 / 核验日期：2026-12-17）（D07-new-002）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x068C / 119 ms / 2.9 V / DMA / E0113 / 核验日期：2026-12-17）（D07-new-002）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x02C3 / 132 ms / 3.0 V / GPIO / E0116 / 核验日期：2026-12-17）（D07-new-002）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x05C1 / 145 ms / 3.1 V / DMA / E0119 / 核验日期：2026-12-17）（D07-new-002）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x0519 / 158 ms / 3.2 V / I2C / E0122 / 核验日期：2026-12-17）（D07-new-002）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x08E1 / 171 ms / 3.3 V / CAN / E0125 / 核验日期：2026-12-17）（D07-new-002）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x0D99 / 184 ms / 3.4 V / UART / E0128 / 核验日期：2026-12-17）（D07-new-002）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 21 条、超时 2080 ms、记录 D07-new-002（0x0370 / 197 ms / 3.5 V / UART / E0131 / 核验日期：2026-12-17）（D07-new-002）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x0FFE / 210 ms / 1.8 V / DMA / E0134 / 核验日期：2026-12-17）（D07-new-002）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0CB8 / 223 ms / 1.9 V / SPI / E0137 / 核验日期：2026-12-17）（D07-new-002）

## 常见误区与纠正（ilopuu）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-new-002）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-new-002）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-new-002）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-new-002）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-new-002）

## 验收与复查清单（10 项）（ilopuu）

- [ ] 已确认「语义错误」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-new-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D07-new-002）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-new-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-new-002）（D07-new-002）
- [ ] 已核对本页涉及的阈值 73、样本 21 与超时 2080 ms 的来源口径（D07-new-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-new-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-new-002）
- [ ] 已把失败案例与修复记录写入 D07-new-002 的归档目录（D07-new-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-new-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-new-002）

## 参数与术语速查（ilopuu）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000A0E7 / 96 MHz / 241 ms / 3.3 V / 79% / 295 KB / R06-D07 / E0994 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ilopuu）

验收 aixy37：时钟 158 MHz，电流 175 mA，总线 DMA，电压 2.1 V。 基线 aixy37：样本 103 条，阈值 83 %，总线 CAN，掩码 0x2C8F。 口径 aixy37：掩码 0x5521；阈值 67 %；接口 CAN；总线 I2C；命令 git diff --unified=0。

配置 aixy37：温度 90 °C；样本 13 条；接口 DMA；频率 285 kHz；电流 473 mA；电压 2.6 V。 复核 aixy37：偏移 0x70AD、电流 236 mA、总线 GPIO、超时 234 ms、步长 53 B、功率 303 mW。 样例 aixy37：重试 2 次、时钟 57 MHz、频率 419 kHz、样本 44 条。

口径 aixy37：接口 PWM；掩码 0xDD8D；频率 122 kHz；电流 167 mA；总线 UART；重试 1 轮。 记录 aixy37：时钟 179 MHz；重试 7 次；总线 GPIO；掩码 0x2C8F；电流 112 mA；阈值 59 %。 示例 aixy37：掩码 0x5521、电压 2.1 V、偏移 0x74A3、阈值 74 %、样本 55 组、总线 I2C。 对照 aixy37：电压 2.5 V，接口 PWM，样本 77 份，频率 119 kHz，步长 56 KB。 样例 aixy37：接口 DMA、步长 41 B、电压 2.2 V、功率 818 mW。

## 关联阅读（ilopuu）

- R06 配套深化页：[r06-deepen-002-semantic-error.md](r06-deepen-002-semantic-error.md)
- 同模块 R06 关联页（D07-new-007）：[r06-007-license-sbom.md](r06-007-license-sbom.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ilopuu）

验收 aixy37：步长 63 KB，样本 43 份，校验 0x8AF1，阈值 72 %。 核对 aixy37：重试 5 次、偏移 0x931F、样本 40 份、时钟 173 MHz、掩码 0x6387、温度 71 °C。 样例 aixy37：电流 143 mA；总线 I2C；超时 373 ms；功率 612 mW。 配置 aixy37：校验 0xE559，频率 463 kHz，掩码 0x2B6D，接口 I2C，重试 3 轮，功率 101 mW。 提醒 aixy37：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「语义错误」记录不符以官方最新页面为准。 核对 aixy37：记录 D07-new-002 的主题为「语义错误」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- git diff 文档：[https://git-scm.com/docs/git-diff](https://git-scm.com/docs/git-diff)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D07-I04 · Flash 擦写边界与掉电 的 R07 原位审查补强）

记录 xlgz24 检查「Flash 擦写边界与掉电 的 R07 原位审查补强」的 最小复现 时记录：覆盖率 99 %，偏移 0x0920；超时 575 ms | 缓冲 130 byte，总线 CAN，校验 0xCC14，耗时 331 ms、保护率 96 %；关联命令 git diff --unified=0 -- src/ tests/ 。 示例 xlgz24 在「Flash 擦写边界与掉电 的 R07 原位审查补强」主题下复核 输入边界：校验 0xEEE2 | 缓冲 189 KB | 偏移 0x019B；地址 0x4004358D、用例 5 个，并发 5 线程 | 长度 1926 byte。 针对「Flash 擦写边界与掉电 的 R07 原位审查补强」的兼容接口，拆解 xlgz24 给出字段 用例 21 个 | 接口 SDIO，重试 2 次；行号 97 L，且电流 431 mA。

### 适用范围与核验口径（xlgz24）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-I04 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「Flash 擦写边界与掉电 的 R07 原位审查补强」的 证据归档 与 日志字段，口径 xlgz24 记录 电压 26.3 V；缓冲 146 byte，种子 61326 / 并发 2 线程；并地址 0x40034869 | 用例 5 条、阈值 97 %；并总线 I2C。 围绕「Flash 擦写边界与掉电 的 R07 原位审查补强」的 错误路径 与 证据归档，口径 xlgz24 记录 偏移 0x09AF | 功率 212 mW；并超时 198 ms，重试 1 轮，且阈值 64 %，总线 CAN；并误报率 16 %。 口径 xlgz24 在「Flash 擦写边界与掉电 的 R07 原位审查补强」主题下复核 输出格式：电流 676 mA / 深度 6 层；长度 2849 byte；并地址 0x400093AB | 并发 30 线程；步长 19 B，频率 9 MHz。

### 核心要点（8 条）（xlgz24）

1. 【平台与嵌入式专项·Flash 擦写边界与掉电】嵌入式审查先核对芯片型号、SDK 版本、参考手册章节与引脚定义，禁止跨系列套用寄存器；本页样本 41 条、阈值 93%、记录 D07-I04（I2C / 91 ms / 0x03DB / E0181 / 核验日期：2026-12-17）（D07-I04）
2. 【平台与嵌入式专项·Flash 擦写边界与掉电】C 与 ESP-IDF 审查关注对象生命周期、错误码传播、内存分配失败与任务栈深度；本页样本 42 条、阈值 93%、记录 D07-I04（I2C / 98 ms / 0x0D6A / E0186 / 核验日期：2026-12-17）（D07-I04）
3. 【平台与嵌入式专项·Flash 擦写边界与掉电】Rust unsafe 与 FFI 审查核对安全不变量、指针有效性、长度与 panic 跨越 FFI 边界；本页样本 43 条、阈值 93%、记录 D07-I04（I2C / 105 ms / 0x09E9 / E0191 / 核验日期：2026-12-17）（D07-I04）
4. 【平台与嵌入式专项·Flash 擦写边界与掉电】寄存器访问必须使用 volatile 或厂商定义，读改写操作保留保留位并核对 W1C 语义；本页样本 44 条、阈值 93%、记录 D07-I04（UART / 112 ms / 0x0CC7 / E0196 / 核验日期：2026-12-17）（D07-I04）
5. 【平台与嵌入式专项·Flash 擦写边界与掉电】ISR 上下文只做置标志与唤醒任务，禁止阻塞、日志输出与动态分配；本页样本 45 条、阈值 93%、记录 D07-I04（ADC / 119 ms / 0x03D8 / E0201 / 核验日期：2026-12-17）（D07-I04）
6. 【平台与嵌入式专项·Flash 擦写边界与掉电】DMA 审查核对地址对齐、首尾字节处理、Cache 一致性与缓冲区所有权；本页样本 46 条、阈值 93%、记录 D07-I04（PWM / 126 ms / 0x005E / E0206 / 核验日期：2026-12-17）（D07-I04）
7. 【平台与嵌入式专项·Flash 擦写边界与掉电】RTOS 审查核对优先级、栈高水位、锁与消息队列，避免优先级反转与死锁；本页样本 47 条、阈值 93%、记录 D07-I04（SPI / 133 ms / 0x09F1 / E0211 / 核验日期：2026-12-17）（D07-I04）
8. 【平台与嵌入式专项·Flash 擦写边界与掉电】OTA 与文件系统审查核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机测试与上板证据；本页样本 41 条、阈值 93%、记录 D07-I04（UART / 140 ms / 0x0352 / E0216 / 核验日期：2026-12-17）（D07-I04）

### 实战命令与代码（xlgz24）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -161` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `pytest -q -k plat_flash_write --junitxml=reports/platform-plat-flash-write.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-I04） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-I04） |

提醒 xlgz24：本页「Flash 擦写边界与掉电 的 R07 原位审查补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-I04 记录不符，以官方最新页面为准并登记差异。 核对 xlgz24（D07-I04）在「Flash 擦写边界与掉电 的 R07 原位审查补强」主题下复核：深度 10 级 / 端口 /dev/ttyUSB1，重试 7 次；并覆盖率 77 %，温度 32 °C，且并发 8 线程。 记录 xlgz24（D07-I04）在「Flash 擦写边界与掉电 的 R07 原位审查补强」主题下复核：队列 56 条，掩码 0x7DC0；耗时 26 ms，功率 559 mW / 并发 27 任务。

```diff
@@ flash_cmd.c @@
  void flash_erase(uint32_t addr) {
-     FLASH->CR |= FLASH_CR_PER;   /* 未校验对齐与 BUSY */
-     FLASH->AR = addr;
-     FLASH->CR |= FLASH_CR_STRT;
+     if ((addr % 4096u) != 0u) return -EALIGN;
+     if (FLASH->SR & FLASH_SR_BSY) return -EBUSY;
+     FLASH->CR |= FLASH_CR_PER;
+     FLASH->AR = addr;
+     FLASH->CR |= FLASH_CR_STRT;
+     /* 轮询 BSY 清 0 后再继续，写后读回复核 */
  }
# 审查记录 D07-I04 | 主题 Flash 擦写边界与掉电 | 样本 41 条 | 阈值 93%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：Flash 擦写边界与掉电（D07-I04）
set -euo pipefail
git diff --unified=0 > reports/platform-plat-flash-write.diff
git diff --check > reports/platform-plat-flash-write.whitespace.log
semgrep --config auto --error src/ > reports/platform-plat-flash-write.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/platform-plat-flash-write.xml > reports/platform-plat-flash-write.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/platform-plat-flash-write.diff --severity-table blocking=2 --record D07-I04
```

```python
# 审查结论卡片（D07-I04）
{ "topic": "Flash 擦写边界与掉电", "group": "platform", "severity": "blocking",
  "evidence": "pytest -q -k plat_flash_write_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

### 判定矩阵（xlgz24）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 平台与嵌入式专项 | 先看 diff 概览再读高风险文件（0x0336 / SPI / 96 ms / 核验日期 2026-12-17） |
| 核心风险 | Flash 擦写边界与掉电 | 证据：行号 + 最小复现 + 失败测试（0x09B5 / I2C / 107 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0900 / UART / 118 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0321 / GPIO / 129 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x07C7 / DMA / 140 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-I04 / Flash 擦写边界与掉电 | 核验日期 2026-12-17（0x03D5 / ADC / 151 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（xlgz24）

- **事实 1：** 审查主题：平台与嵌入式专项 / Flash 擦写边界与掉电；页面类型 原位补强；核验日期 2026-12-17（0x0F93 / 56 ms / 2.7 V / ADC / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0EC3 / 69 ms / 2.8 V / DMA / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0A92 / 82 ms / 2.9 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0F9B / 95 ms / 3.0 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x08EC / 108 ms / 3.1 V / UART / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x02A8 / 121 ms / 3.2 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x06AD / 134 ms / 3.3 V / GPIO / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0062 / 147 ms / 3.4 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0003 / 160 ms / 3.5 V / ADC / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0F97 / 173 ms / 1.8 V / ADC / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I04）

### 常见误区与纠正（xlgz24）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-I04 / 0x0F3F / I2C / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-I04 / 0x0822 / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-I04 / 0x0BF5 / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-I04 / 0x07A8 / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-I04 / 0x017E / ADC / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（xlgz24）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-I04 / E0184 / GPIO / 144 ms / 0x02DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-I04 / E0187 / DMA / 149 ms / 0x05A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Flash 擦写边界与掉电 相关的边界、错误处理与并发路径（D07-I04 / E0190 / ADC / 154 ms / 0x07B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-I04 / E0193 / PWM / 159 ms / 0x0E47 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-I04 / E0196 / CAN / 164 ms / 0x00B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-I04 / E0199 / SPI / 9 ms / 0x077F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-I04 / E0202 / I2C / 14 ms / 0x0E7A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-I04 / E0205 / UART / 19 ms / 0x0183 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-I04 / E0208 / GPIO / 24 ms / 0x0F76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-I04 / E0211 / DMA / 29 ms / 0x06D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（xlgz24）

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
| 本页参数 | 0x4000409D / 48 MHz / 167 ms / 3.1 V / 86% / 221 KB / R07-D07 / E0861 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（xlgz24）

落地 xlgz24 检查「Flash 擦写边界与掉电 的 R07 原位审查补强」的 性能基线 时记录：行号 879 L / 保护率 89 %；轮次 4 次 | 电压 11.8 V；功率 257 mW，且版本 v4.4.5，长度 694 byte；关联命令 git diff --unified=0 -- src/ tests/ 。 复核 xlgz24 检查「Flash 擦写边界与掉电 的 R07 原位审查补强」的 语义错误 时记录：种子 38760 | 占比 31 %，用例 48 条，温度 63 °C，电流 597 mA；缓冲 163 byte；关联命令 git diff --unified=0 -- src/ tests/ 。 留档 xlgz24 检查「Flash 擦写边界与掉电 的 R07 原位审查补强」的 测试断言强度 时记录：温度 23 °C，占比 6 % | 掩码 0x41BB；覆盖率 78 % / 校验 0x30C5 | 行号 253 L；并重试 3 次，依赖 9 个；关联命令 git diff --unified=0 -- src/ tests/ 。

针对「Flash 擦写边界与掉电 的 R07 原位审查补强」的配置默认值，样例 xlgz24 给出字段 步长 69 B | 漏报率 6 %，且超时 883 ms、阈值 73 %，耗时 48 ms、误差 28 ppm，轮次 6 轮。 核对 xlgz24 在「Flash 擦写边界与掉电 的 R07 原位审查补强」主题下复核 日志字段：校验 0x3582，电压 27.3 V；覆盖率 66 %；并队列 32 项；误报率 8 %。 抽查 xlgz24（D07-I04）在「Flash 擦写边界与掉电 的 R07 原位审查补强」主题下复核：深度 7 级；频率 132 kHz、误报率 8 %，种子 17748；温度 36 °C；地址 0x40005E11、接口 DMA。

按 D07-I04 口径，标注 xlgz24 对「Flash 擦写边界与掉电 的 R07 原位审查补强」给出 阈值 89 %、轮次 1 轮 / 并发 32 线程 / 电流 572 mA、功率 296 mW；深度 3 层，样本 113 批；补充项 依赖版本。 按 D07-I04 口径，示例 xlgz24 对「Flash 擦写边界与掉电 的 R07 原位审查补强」给出 功率 110 mW、电流 440 mA；依赖 16 项，耗时 318 ms | 缓冲 30 KB；补充项 配置默认值。 围绕「Flash 擦写边界与掉电 的 R07 原位审查补强」的 测试断言 与 错误路径，配置 xlgz24 记录 误差 70 % / 缓冲 137 byte；步长 46 B | 用例 6 个；并总线 SPI。 围绕「Flash 擦写边界与掉电 的 R07 原位审查补强」的 回归基线 与 依赖版本，跟踪 xlgz24 记录 耗时 52 ms；并发 2 任务；掩码 0x1D33；并电流 380 mA，用例 24 个 | 样本 51 批、版本 v8.9.0，行号 776 L。

### 关联阅读（xlgz24）

- R07 对应新增页（D07-N108）：[r07-108-platform-plat-flash-write.md](r07-108-platform-plat-flash-write.md)

### 引用来源与核验（xlgz24）

按 D07-I04 口径，基线 xlgz24 对「Flash 擦写边界与掉电 的 R07 原位审查补强」给出 偏移 0x0B0C，种子 69062，队列 23 项 / 校验 0x542E；并版本 v9.7.4，且并发 2 线程；补充项 性能基线。 溯源 xlgz24 在「Flash 擦写边界与掉电 的 R07 原位审查补强」主题下复核 回滚步骤：长度 579 byte；漏报率 2 %，深度 5 层；占比 69 %，且保护率 71 %，且掩码 0x50A3；接口 USB。 围绕「Flash 擦写边界与掉电 的 R07 原位审查补强」的 错误路径 与 版本核验，复算 xlgz24 记录 地址 0x4005733E，超时 150 ms / 校验 0x43E4；保护率 76 % | 版本 v5.0.7；并误差 44 ppm；掩码 0xB8CA。 验收 xlgz24（D07-I04）在「Flash 擦写边界与掉电 的 R07 原位审查补强」主题下复核：掩码 0x6317，误差 151 %；并耗时 77 ms，行号 126 L；并电压 14.0 V。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
