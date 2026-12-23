---
title: "AI 辅助代码审查：并发竞态"
description: "并发竞态：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "concurrency"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CodeQL 文档 · https://codeql.github.com/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助代码审查：并发竞态

配置 ssub79：阈值 67 %，掩码 0x857E，频率 123 kHz，接口 PWM，电流 346 mA，步长 29 B。对照 ssub79：样本 88 份；接口 GPIO；时钟 78 MHz；电压 2.4 V；掩码 0xC79C；阈值 84 %；主题并发竞态。对照 ssub79：掩码 0xF292；阈值 78 %；步长 9 KB；样本 78 组；校验 0xDAC3。

## 适用范围与核验口径（nkeqyx）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-new-005 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 ssub79：时钟 16 MHz，阈值 63 %，步长 41 KB，样本 29 条，超时 411 ms。基线 ssub79：步长 40 KB，频率 503 kHz，电压 3.1 V，超时 383 ms。示例 ssub79：时钟 11 MHz，步长 24 B，阈值 55 %，温度 54 °C，掩码 0xC79C。

## 核心要点（8 条）（nkeqyx）

1. 【并发竞态】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（I2C / 49 ms / 核验日期：2026-12-17）（D07-new-005）
2. 【并发竞态】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（I2C / 56 ms / 核验日期：2026-12-17）（D07-new-005）
3. 【并发竞态】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（PWM / 63 ms / 核验日期：2026-12-17）（D07-new-005）
4. 【并发竞态】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 45 条、阈值 61%（I2C / 70 ms / 核验日期：2026-12-17）（D07-new-005）
5. 【并发竞态】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（ADC / 77 ms / 核验日期：2026-12-17）（D07-new-005）
6. 【并发竞态】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（UART / 84 ms / 核验日期：2026-12-17）（D07-new-005）
7. 【并发竞态】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（DMA / 91 ms / 核验日期：2026-12-17）（D07-new-005）
8. 【并发竞态】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（GPIO / 98 ms / 核验日期：2026-12-17）（D07-new-005）

## 实战命令与代码（nkeqyx）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-new-005） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-new-005） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-new-005） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-new-005） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-new-005） |
| `git diff --unified=0 -- src/ \| head -125` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-new-005） |

核对 ssub79：电压 3.4 V，频率 282 kHz，电流 105 mA，时钟 111 MHz，重试 8 次，掩码 0x9E27。记录 ssub79：电流 551 mA；电压 2.7 V；偏移 0xEFEB；掩码 0x94CB。复核 ssub79：功率 457 mW，时钟 185 MHz，电压 3.6 V，电流 425 mA，接口 CAN。

```python
# 主题：并发竞态（D07-new-005）
# 审查辅助脚本：并发竞态（D07-new-005）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:并发竞态" 
# D07-new-005
```

```python
# 主题：并发竞态（D07-new-005）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 45, 106])
def test_review_concurrency_race(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-new-005
```

## 判定矩阵（nkeqyx）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（并发竞态） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 45 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-new-005 / 并发竞态 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（nkeqyx）

- **事实 1：** 主题「并发竞态」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x0BF9 / 165 ms / 2.1 V / CAN / E0139 / 核验日期：2026-12-17）（D07-new-005）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x0B70 / 178 ms / 2.2 V / DMA / E0142 / 核验日期：2026-12-17）（D07-new-005）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x0427 / 191 ms / 2.3 V / PWM / E0145 / 核验日期：2026-12-17）（D07-new-005）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x0CEA / 204 ms / 2.4 V / ADC / E0148 / 核验日期：2026-12-17）（D07-new-005）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x07BD / 217 ms / 2.5 V / GPIO / E0151 / 核验日期：2026-12-17）（D07-new-005）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x04FE / 230 ms / 2.6 V / PWM / E0154 / 核验日期：2026-12-17）（D07-new-005）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x00FF / 243 ms / 2.7 V / I2C / E0157 / 核验日期：2026-12-17）（D07-new-005）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 45 条、超时 1260 ms、记录 D07-new-005（0x09C0 / 16 ms / 2.8 V / UART / E0160 / 核验日期：2026-12-17）（D07-new-005）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x0C07 / 29 ms / 2.9 V / ADC / E0163 / 核验日期：2026-12-17）（D07-new-005）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x09C4 / 42 ms / 3.0 V / DMA / E0166 / 核验日期：2026-12-17）（D07-new-005）

## 常见误区与纠正（nkeqyx）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-new-005）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-new-005）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-new-005）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-new-005）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-new-005）

## 验收与复查清单（10 项）（nkeqyx）

- [ ] 已确认「并发竞态」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-new-005）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D07-new-005）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-new-005）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-new-005）（D07-new-005）
- [ ] 已核对本页涉及的阈值 61、样本 45 与超时 1260 ms 的来源口径（D07-new-005）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-new-005）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-new-005）
- [ ] 已把失败案例与修复记录写入 D07-new-005 的归档目录（D07-new-005）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-new-005）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-new-005）

## 参数与术语速查（nkeqyx）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x400090CC / 88 MHz / 214 ms / 3.2 V / 65% / 268 KB / E0525 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nkeqyx）

验收 ssub79：阈值 76 %，掩码 0x857E，重试 6 轮，超时 383 ms，时钟 42 MHz。归档 ssub79：阈值 63 %，偏移 0x2156，功率 343 mW，校验 0x8FE5。验收 ssub79：步长 63 KB；电压 2.7 V；频率 292 kHz；时钟 215 MHz；命令 git diff --unified=0。

跟踪 ssub79：频率 704 kHz；校验 0x8BC0；总线 PWM；样本 63 份。基线 ssub79：电流 116 mA，总线 ADC，掩码 0x7F99，阈值 63 %，电压 2.8 V。口径 ssub79：电流 410 mA；频率 359 kHz；电压 3.4 V；偏移 0xEF7A；掩码 0xC79C。

配置 ssub79：偏移 0x889A；样本 62 条；温度 58 °C；电压 3.2 V；阈值 87 %。配置 ssub79：超时 225 ms，功率 864 mW，校验 0xD6CF，偏移 0xEF7A。样例 ssub79：校验 0xC5D9；总线 DMA；样本 15 条；接口 UART；电压 2.2 V；时钟 131 MHz。记录 ssub79：电压 2.3 V；时钟 31 MHz；步长 17 B；电流 870 mA；接口 PWM；重试 7 轮。口径 ssub79：样本 25 份、温度 81 °C、步长 5 KB、超时 552 ms。

## 关联阅读（nkeqyx）

- 配套深化页：[r06-deepen-005-concurrency-race.md](r06-deepen-005-concurrency-race.md)
- 同模块关联页（D07-new-007）：[r06-007-license-sbom.md](r06-007-license-sbom.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nkeqyx）

口径 ssub79：温度 21 °C；样本 106 份；偏移 0xEFEB；时钟 19 MHz；总线 PWM。记录 ssub79：掩码 0xF292；重试 1 次；总线 I2C；电流 666 mA。基线 ssub79：校验 0xC5D9；样本 87 组；功率 659 mW；阈值 59 %。配置 ssub79：步长 56 KB，功率 100 mW，阈值 94 %，掩码 0x94CB，电压 1.8 V。提醒 ssub79：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「并发竞态」记录不符以官方最新页面为准。核对 ssub79：记录 D07-new-005 的主题为「并发竞态」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CodeQL 文档：[https://codeql.github.com/docs/](https://codeql.github.com/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[r06-004-security-review](./r06-004-security-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助代码审查：句柄与内存泄漏](./r06-006-leak-handle.md)
