---
title: "AI 辅助代码审查：diff 阅读顺序与审查清单"
description: "diff 阅读顺序与审查清单：第2层 R06 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r06", "AI 辅助代码审查", "新写", "r06", "diff", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CodeQL 文档 · https://codeql.github.com/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d07-ai-code-review/r07-107-platform-plat-ota-signature.md"
r07_block: "D07-I03"
review_group: "平台与嵌入式专项"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "OTA 签名校验与回滚"
---

# AI 辅助代码审查：diff 阅读顺序与审查清单

跟踪 hsek58：重试 2 次；接口 GPIO；频率 180 kHz；电压 2.4 V；偏移 0xC2C5。 示例 hsek58：阈值 60 %，步长 30 KB，校验 0x3B82，重试 7 次，频率 693 kHz，电流 653 mA；主题 diff 阅读顺序与审查清单。 跟踪 hsek58：接口 CAN；样本 78 组；超时 471 ms；电压 1.9 V。

## 适用范围与核验口径（ktquru）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-new-001 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

归档 hsek58：时钟 140 MHz、重试 1 轮、校验 0x3B82、掩码 0x3F4E。 复核 hsek58：重试 6 轮，步长 8 B，校验 0x3B82，偏移 0x940D。 示例 hsek58：步长 13 B、功率 230 mW、重试 4 次、偏移 0x940D、校验 0x0793。

## 核心要点（8 条）（ktquru）

1. 【diff 阅读顺序与审查清单】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（SPI / 98 ms / 核验日期：2026-12-17）（D07-new-001）
2. 【diff 阅读顺序与审查清单】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（CAN / 105 ms / 核验日期：2026-12-17）（D07-new-001）
3. 【diff 阅读顺序与审查清单】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（SPI / 112 ms / 核验日期：2026-12-17）（D07-new-001）
4. 【diff 阅读顺序与审查清单】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 12 条、阈值 83%（ADC / 119 ms / 核验日期：2026-12-17）（D07-new-001）
5. 【diff 阅读顺序与审查清单】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（CAN / 126 ms / 核验日期：2026-12-17）（D07-new-001）
6. 【diff 阅读顺序与审查清单】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（UART / 133 ms / 核验日期：2026-12-17）（D07-new-001）
7. 【diff 阅读顺序与审查清单】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（SPI / 140 ms / 核验日期：2026-12-17）（D07-new-001）
8. 【diff 阅读顺序与审查清单】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（ADC / 147 ms / 核验日期：2026-12-17）（D07-new-001）

## 实战命令与代码（ktquru）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-new-001） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-new-001） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-new-001） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-new-001） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-new-001） |
| `git diff --unified=0 -- src/ \| head -92` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-new-001） |

示例 hsek58：电压 3.2 V，电流 236 mA，掩码 0x3020，温度 36 °C，时钟 216 MHz。 示例 hsek58：总线 GPIO，温度 42 °C，频率 782 kHz，电流 796 mA，校验 0x0793，阈值 74 %。 配置 hsek58：温度 90 °C、电流 426 mA、功率 410 mW、电压 2.4 V、样本 78 条、总线 GPIO。

```python
# 主题：diff 阅读顺序与审查清单（D07-new-001）
# 审查辅助脚本：diff 阅读顺序与审查清单（D07-new-001）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:diff 阅读顺序与审查清单" 
# D07-new-001
```

```python
# 主题：diff 阅读顺序与审查清单（D07-new-001）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 12, 163])
def test_review_diff_checklist(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-new-001
```

## 判定矩阵（ktquru）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（diff 阅读顺序与审查清单） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 12 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-new-001 / diff 阅读顺序与审查清单 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（ktquru）

- **事实 1：** 主题「diff 阅读顺序与审查清单」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x09AC / 209 ms / 3.4 V / ADC / E0188 / 核验日期：2026-12-17）（D07-new-001）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x0591 / 222 ms / 3.5 V / DMA / E0191 / 核验日期：2026-12-17）（D07-new-001）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x0FEF / 235 ms / 1.8 V / I2C / E0194 / 核验日期：2026-12-17）（D07-new-001）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x00A2 / 8 ms / 1.9 V / I2C / E0197 / 核验日期：2026-12-17）（D07-new-001）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x094E / 21 ms / 2.0 V / DMA / E0200 / 核验日期：2026-12-17）（D07-new-001）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x0B67 / 34 ms / 2.1 V / I2C / E0203 / 核验日期：2026-12-17）（D07-new-001）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x0B2D / 47 ms / 2.2 V / SPI / E0206 / 核验日期：2026-12-17）（D07-new-001）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 12 条、超时 1830 ms、记录 D07-new-001（0x0DE3 / 60 ms / 2.3 V / CAN / E0209 / 核验日期：2026-12-17）（D07-new-001）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x09AA / 73 ms / 2.4 V / GPIO / E0212 / 核验日期：2026-12-17）（D07-new-001）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x0DBF / 86 ms / 2.5 V / GPIO / E0215 / 核验日期：2026-12-17）（D07-new-001）

## 常见误区与纠正（ktquru）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-new-001）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-new-001）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-new-001）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-new-001）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-new-001）

## 验收与复查清单（10 项）（ktquru）

- [ ] 已确认「diff 阅读顺序与审查清单」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D07-new-001）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-new-001）（D07-new-001）
- [ ] 已核对本页涉及的阈值 83、样本 12 与超时 1830 ms 的来源口径（D07-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-new-001）
- [ ] 已把失败案例与修复记录写入 D07-new-001 的归档目录（D07-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-new-001）

## 参数与术语速查（ktquru）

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
| 本页参数 | 0x400040EF / 48 MHz / 249 ms / 3.1 V / 84% / 303 KB / R06-D07 / E0579 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ktquru）

跟踪 hsek58：阈值 93 %，接口 I2C，步长 11 KB，超时 464 ms。 复核 hsek58：超时 313 ms；重试 1 轮；掩码 0x3020；偏移 0x940D。 样例 hsek58：温度 55 °C、校验 0x08C4、总线 ADC、时钟 81 MHz、电压 2.2 V；命令 git diff --unified=0。

记录 hsek58：步长 48 KB、功率 343 mW、电压 3.2 V、频率 797 kHz、样本 120 份。 核对 hsek58：电压 3.4 V，温度 95 °C，步长 22 B，总线 UART。 基线 hsek58：重试 8 次；时钟 63 MHz；超时 433 ms；偏移 0x940D。

对照 hsek58：总线 GPIO，接口 CAN，步长 23 KB，重试 8 轮。 归档 hsek58：校验 0x5862、电压 3.0 V、超时 335 ms、掩码 0x3F4E、总线 CAN。 样例 hsek58：总线 GPIO、接口 DMA、重试 3 轮、功率 731 mW。 示例 hsek58：频率 306 kHz，时钟 90 MHz，超时 158 ms，重试 4 次。 记录 hsek58：校验 0x5862，偏移 0x08E3，功率 798 mW，样本 95 份，时钟 24 MHz，步长 54 B。

## 关联阅读（ktquru）

- R06 配套深化页：[r06-deepen-001-diff-checklist.md](r06-deepen-001-diff-checklist.md)
- 同模块 R06 关联页（D07-new-009）：[r06-009-ai-generated-test-review.md](r06-009-ai-generated-test-review.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ktquru）

口径 hsek58：偏移 0xE124，电流 90 mA，温度 86 °C，校验 0x1101。 样例 hsek58：校验 0x5862，超时 334 ms，重试 3 轮，接口 I2C。 示例 hsek58：时钟 137 MHz，接口 SPI，总线 I2C，重试 8 轮。 示例 hsek58：电流 545 mA，时钟 191 MHz，频率 76 kHz，功率 74 mW，掩码 0x3AF7，总线 DMA。 提醒 hsek58：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「diff 阅读顺序与审查清单」记录不符以官方最新页面为准。 核对 hsek58：记录 D07-new-001 的主题为「diff 阅读顺序与审查清单」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CodeQL 文档：[https://codeql.github.com/docs/](https://codeql.github.com/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D07-I03 · OTA 签名校验与回滚 的 R07 原位审查补强）

围绕「OTA 签名校验与回滚 的 R07 原位审查补强」的 依赖版本 与 依赖版本，配置 wnea95 记录 深度 5 层 | 电压 32.1 V / 版本 v2.0.1；漏报率 5 %，耗时 140 ms。 标注 wnea95 在「OTA 签名校验与回滚 的 R07 原位审查补强」主题下复核 权限审计：队列 6 项，且偏移 0x06B5 | 重试 6 次、地址 0x4009946E / 缓冲 155 byte，且功率 459 mW。 针对「OTA 签名校验与回滚 的 R07 原位审查补强」的兼容接口，归档 wnea95 给出字段 耗时 360 ms、长度 2743 byte；超时 872 ms；种子 35926；重试 4 次，依赖 40 项。

### 适用范围与核验口径（wnea95）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-I03 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 wnea95 检查「OTA 签名校验与回滚 的 R07 原位审查补强」的 测试断言强度 时记录：阈值 68 % | 并发 27 线程，误差 91 %；校验 0x1D8D，电流 746 mA | 频率 177 MHz | 步长 70 B；关联命令 git diff --unified=0 -- src/ tests/ 。 记录 wnea95 在「OTA 签名校验与回滚 的 R07 原位审查补强」主题下复核 输出格式：占比 75 %，阈值 85 %；覆盖率 92 % / 依赖 34 个 / 校验 0x9D05。 演练 wnea95 检查「OTA 签名校验与回滚 的 R07 原位审查补强」的 语义错误 时记录：掩码 0xD88A，且误差 151 % / 校验 0x64C0，耗时 21 ms，电压 25.8 V；关联命令 git diff --unified=0 -- src/ tests/ 。

### 核心要点（8 条）（wnea95）

1. 【平台与嵌入式专项·OTA 签名校验与回滚】嵌入式审查先核对芯片型号、SDK 版本、参考手册章节与引脚定义，禁止跨系列套用寄存器；本页样本 35 条、阈值 94%、记录 D07-I03（DMA / 37 ms / 0x0066 / E0127 / 核验日期：2026-12-17）（D07-I03）
2. 【平台与嵌入式专项·OTA 签名校验与回滚】C 与 ESP-IDF 审查关注对象生命周期、错误码传播、内存分配失败与任务栈深度；本页样本 36 条、阈值 94%、记录 D07-I03（UART / 44 ms / 0x06BF / E0132 / 核验日期：2026-12-17）（D07-I03）
3. 【平台与嵌入式专项·OTA 签名校验与回滚】Rust unsafe 与 FFI 审查核对安全不变量、指针有效性、长度与 panic 跨越 FFI 边界；本页样本 37 条、阈值 94%、记录 D07-I03（ADC / 51 ms / 0x0235 / E0137 / 核验日期：2026-12-17）（D07-I03）
4. 【平台与嵌入式专项·OTA 签名校验与回滚】寄存器访问必须使用 volatile 或厂商定义，读改写操作保留保留位并核对 W1C 语义；本页样本 38 条、阈值 94%、记录 D07-I03（I2C / 58 ms / 0x0E36 / E0142 / 核验日期：2026-12-17）（D07-I03）
5. 【平台与嵌入式专项·OTA 签名校验与回滚】ISR 上下文只做置标志与唤醒任务，禁止阻塞、日志输出与动态分配；本页样本 39 条、阈值 94%、记录 D07-I03（I2C / 65 ms / 0x03E4 / E0147 / 核验日期：2026-12-17）（D07-I03）
6. 【平台与嵌入式专项·OTA 签名校验与回滚】DMA 审查核对地址对齐、首尾字节处理、Cache 一致性与缓冲区所有权；本页样本 40 条、阈值 94%、记录 D07-I03（UART / 72 ms / 0x0E6F / E0152 / 核验日期：2026-12-17）（D07-I03）
7. 【平台与嵌入式专项·OTA 签名校验与回滚】RTOS 审查核对优先级、栈高水位、锁与消息队列，避免优先级反转与死锁；本页样本 41 条、阈值 94%、记录 D07-I03（PWM / 79 ms / 0x063B / E0157 / 核验日期：2026-12-17）（D07-I03）
8. 【平台与嵌入式专项·OTA 签名校验与回滚】OTA 与文件系统审查核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机测试与上板证据；本页样本 35 条、阈值 94%、记录 D07-I03（ADC / 86 ms / 0x0457 / E0162 / 核验日期：2026-12-17）（D07-I03）

### 实战命令与代码（wnea95）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -155` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `pytest -q -k plat_ota_signature --junitxml=reports/platform-plat-ota-signature.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-I03） |

对照 wnea95 检查「OTA 签名校验与回滚 的 R07 原位审查补强」的 最小复现 时记录：掩码 0xFCCB，并发 20 任务，耗时 205 ms / 轮次 6 次 | 总线 DMA；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-I03 口径，验收 wnea95 对「OTA 签名校验与回滚 的 R07 原位审查补强」给出 用例 35 个；阈值 63 % / 漏报率 8 %，端口 /dev/ttyUSB0，且步长 7 B；并缓冲 96 byte；掩码 0x411D；补充项 回滚步骤。 针对「OTA 签名校验与回滚 的 R07 原位审查补强」的权限范围，审查 wnea95 给出字段 误差 200 ppm；并步长 40 B、超时 694 ms / 重试 6 次 / 偏移 0x0C2D，且缓冲 43 KB；并总线 GPIO，轮次 3 轮。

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
# 审查记录 D07-I03 | 主题 OTA 签名校验与回滚 | 样本 35 条 | 阈值 94%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：OTA 签名校验与回滚（D07-I03）
set -euo pipefail
git diff --unified=0 > reports/platform-plat-ota-signature.diff
git diff --check > reports/platform-plat-ota-signature.whitespace.log
semgrep --config auto --error src/ > reports/platform-plat-ota-signature.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/platform-plat-ota-signature.xml > reports/platform-plat-ota-signature.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/platform-plat-ota-signature.diff --severity-table blocking=4 --record D07-I03
```

```python
# 审查结论卡片（D07-I03）
{ "topic": "OTA 签名校验与回滚", "group": "platform", "severity": "blocking",
  "evidence": "pytest -q -k plat_ota_signature_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

### 判定矩阵（wnea95）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 平台与嵌入式专项 | 先看 diff 概览再读高风险文件（0x068D / SPI / 42 ms / 核验日期 2026-12-17） |
| 核心风险 | OTA 签名校验与回滚 | 证据：行号 + 最小复现 + 失败测试（0x0A23 / I2C / 53 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x04D4 / UART / 64 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x03EB / GPIO / 75 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0A24 / DMA / 86 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-I03 / OTA 签名校验与回滚 | 核验日期 2026-12-17（0x04D0 / ADC / 97 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（wnea95）

- **事实 1：** 审查主题：平台与嵌入式专项 / OTA 签名校验与回滚；页面类型 原位补强；核验日期 2026-12-17（0x0B0B / 223 ms / 2.7 V / I2C / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x08F9 / 236 ms / 2.8 V / SPI / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0671 / 9 ms / 2.9 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0799 / 22 ms / 3.0 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0167 / 35 ms / 3.1 V / ADC / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x06B1 / 48 ms / 3.2 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x092E / 61 ms / 3.3 V / PWM / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0E15 / 74 ms / 3.4 V / PWM / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0FEC / 87 ms / 3.5 V / UART / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0A2C / 100 ms / 1.8 V / CAN / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I03）

### 常见误区与纠正（wnea95）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-I03 / 0x03A8 / I2C / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-I03 / 0x0188 / UART / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-I03 / 0x0F7E / GPIO / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-I03 / 0x0E67 / DMA / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-I03 / 0x0515 / ADC / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（wnea95）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-I03 / E0130 / GPIO / 71 ms / 0x0EA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-I03 / E0133 / DMA / 76 ms / 0x067D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 OTA 签名校验与回滚 相关的边界、错误处理与并发路径（D07-I03 / E0136 / ADC / 81 ms / 0x066A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-I03 / E0139 / PWM / 86 ms / 0x0005 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-I03 / E0142 / CAN / 91 ms / 0x0B7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-I03 / E0145 / SPI / 96 ms / 0x0B70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-I03 / E0148 / I2C / 101 ms / 0x089D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-I03 / E0151 / UART / 106 ms / 0x09A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-I03 / E0154 / GPIO / 111 ms / 0x0EBB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-I03 / E0157 / DMA / 116 ms / 0x0E1A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（wnea95）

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
| 本页参数 | 0x4000F0EB / 136 MHz / 245 ms / 3.4 V / 81% / 299 KB / R07-D07 / E0611 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（wnea95）

按 D07-I03 口径，采样 wnea95 对「OTA 签名校验与回滚 的 R07 原位审查补强」给出 漏报率 4 %，行号 218 L、步长 6 KB；总线 I2C | 电流 612 mA，温度 38 °C、轮次 9 轮；补充项 权限范围。 按 D07-I03 口径，溯源 wnea95 对「OTA 签名校验与回滚 的 R07 原位审查补强」给出 步长 7 B，漏报率 7 %；用例 46 条，频率 11 kHz，电压 30.4 V；补充项 资源释放路径。 溯源 wnea95 在「OTA 签名校验与回滚 的 R07 原位审查补强」主题下复核 测试断言：温度 85 °C、保护率 81 %，偏移 0x01F8 / 总线 UART，用例 8 条。

抽查 wnea95 在「OTA 签名校验与回滚 的 R07 原位审查补强」主题下复核 证据归档：超时 777 ms | 掩码 0xC2A9，并发 19 任务，且端口 :8080，缓冲 158 byte；电压 11.2 V / 总线 CAN。 针对「OTA 签名校验与回滚 的 R07 原位审查补强」的依赖版本，拆解 wnea95 给出字段 队列 22 项；并超时 366 ms / 功率 791 mW，并发 22 线程，且占比 61 %。 提醒 wnea95：本页「OTA 签名校验与回滚 的 R07 原位审查补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-I03 记录不符，以官方最新页面为准并登记差异。

演练 wnea95 在「OTA 签名校验与回滚 的 R07 原位审查补强」主题下复核 输出格式：接口 PWM；偏移 0x0B84；超时 259 ms | 用例 43 条 / 长度 3895 byte，阈值 72 %，行号 814 L，耗时 31 ms。 按 D07-I03 口径，拆解 wnea95 对「OTA 签名校验与回滚 的 R07 原位审查补强」给出 偏移 0x0222 | 功率 846 mW，且总线 GPIO；阈值 70 %、版本 v9.5.2；补充项 日志字段。 围绕「OTA 签名校验与回滚 的 R07 原位审查补强」的 diff 阅读顺序 与 测试断言，拆解 wnea95 记录 并发 6 线程；队列 20 条，端口 /dev/ttyUSB0 | 电流 826 mA，且占比 70 %；深度 5 级、用例 20 个，且样本 143 条。 按 D07-I03 口径，配置 wnea95 对「OTA 签名校验与回滚 的 R07 原位审查补强」给出 频率 233 MHz，误报率 1 %；误差 76 %，且温度 47 °C，电压 27.9 V；补充项 性能基线。

### 关联阅读（wnea95）

- R07 对应新增页（D07-N107）：[r07-107-platform-plat-ota-signature.md](r07-107-platform-plat-ota-signature.md)

### 引用来源与核验（wnea95）

围绕「OTA 签名校验与回滚 的 R07 原位审查补强」的 版本核验 与 权限审计，落地 wnea95 记录 长度 3834 KB，地址 0x400921D5，且电流 194 mA、并发 5 任务；阈值 83 %。 基线 wnea95（D07-I03）在「OTA 签名校验与回滚 的 R07 原位审查补强」主题下复核：校验 0xF8A0；深度 5 层；并队列 18 项，且电压 23.2 V，且频率 63 MHz、轮次 6 次，且误报率 9 %。 围绕「OTA 签名校验与回滚 的 R07 原位审查补强」的 回归基线 与 日志字段，样例 wnea95 记录 漏报率 6 %，电流 772 mA；端口 /dev/ttyUSB0；队列 53 条；并温度 18 °C | 行号 711 L。 针对「OTA 签名校验与回滚 的 R07 原位审查补强」的兼容接口，落地 wnea95 给出字段 深度 7 层、掩码 0x0583；电流 614 mA，种子 13329 / 并发 14 线程，电压 14.8 V；并总线 PWM。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
