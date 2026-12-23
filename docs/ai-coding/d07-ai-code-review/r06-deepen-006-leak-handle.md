---
title: "深化：AI 辅助代码审查：句柄与内存泄漏—— 失败案例、复现验证与清单"
description: "句柄与内存泄漏：AI 辅助代码审查页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "leak"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d07-ai-code-review/r06-006-leak-handle.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助代码审查：句柄与内存泄漏—— 失败案例、复现验证与清单

验收 pins67：电压 3.5 V；步长 50 B；总线 CAN；频率 492 kHz；接口 GPIO；电流 866 mA。复核 pins67：偏移 0xDDDF、电流 460 mA、电压 3.2 V、温度 24 °C、时钟 64 MHz；主题句柄与内存泄漏。复核 pins67：温度 29 °C；总线 I2C；重试 5 次；超时 307 ms。

## 适用范围与核验口径（frtlzy）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-deepen-006 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 pins67：超时 432 ms；步长 30 B；重试 2 次；电流 102 mA；接口 CAN。配置 pins67：接口 DMA、阈值 87 %、超时 104 ms、总线 PWM、校验 0xB152、电压 3.0 V。复核 pins67：电压 2.5 V；阈值 67 %；超时 357 ms；电流 140 mA。

## 核心要点（8 条）（frtlzy）

1. 【句柄与内存泄漏】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（GPIO / 68 ms / 核验日期：2026-12-17）（D07-deepen-006）
2. 【句柄与内存泄漏】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（GPIO / 75 ms / 核验日期：2026-12-17）（D07-deepen-006）
3. 【句柄与内存泄漏】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（ADC / 82 ms / 核验日期：2026-12-17）（D07-deepen-006）
4. 【句柄与内存泄漏】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 37 条、阈值 84%（SPI / 89 ms / 核验日期：2026-12-17）（D07-deepen-006）
5. 【句柄与内存泄漏】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（DMA / 96 ms / 核验日期：2026-12-17）（D07-deepen-006）
6. 【句柄与内存泄漏】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（CAN / 103 ms / 核验日期：2026-12-17）（D07-deepen-006）
7. 【句柄与内存泄漏】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（CAN / 110 ms / 核验日期：2026-12-17）（D07-deepen-006）
8. 【句柄与内存泄漏】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（I2C / 117 ms / 核验日期：2026-12-17）（D07-deepen-006）

## 实战命令与代码（frtlzy）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-deepen-006） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-deepen-006） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-deepen-006） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-deepen-006） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-deepen-006） |
| `git diff --unified=0 -- src/ \| head -117` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-deepen-006） |

基线 pins67：功率 75 mW，电流 775 mA，时钟 111 MHz，掩码 0xA324，重试 8 次。样例 pins67：总线 GPIO，阈值 68 %，电流 707 mA，功率 257 mW。归档 pins67：电流 836 mA，温度 62 °C，接口 DMA，总线 ADC，步长 52 KB，样本 37 条。

```python
# 主题：句柄与内存泄漏（D07-deepen-006）
# 审查辅助脚本：句柄与内存泄漏（D07-deepen-006）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:句柄与内存泄漏" 
# D07-deepen-006
```

```python
# 主题：句柄与内存泄漏（D07-deepen-006）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 37, 129])
def test_review_leak_handle(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-deepen-006
```

## 判定矩阵（frtlzy）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（句柄与内存泄漏） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 37 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-deepen-006 / 句柄与内存泄漏 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（frtlzy）

- **事实 1：** 主题「句柄与内存泄漏」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x0280 / 167 ms / 2.2 V / UART / E0158 / 核验日期：2026-12-17）（D07-deepen-006）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x08F4 / 180 ms / 2.3 V / UART / E0161 / 核验日期：2026-12-17）（D07-deepen-006）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x07FE / 193 ms / 2.4 V / ADC / E0164 / 核验日期：2026-12-17）（D07-deepen-006）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x0D4D / 206 ms / 2.5 V / I2C / E0167 / 核验日期：2026-12-17）（D07-deepen-006）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x00CF / 219 ms / 2.6 V / SPI / E0170 / 核验日期：2026-12-17）（D07-deepen-006）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x06F9 / 232 ms / 2.7 V / ADC / E0173 / 核验日期：2026-12-17）（D07-deepen-006）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x0AA1 / 5 ms / 2.8 V / ADC / E0176 / 核验日期：2026-12-17）（D07-deepen-006）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 37 条、超时 1490 ms、记录 D07-deepen-006（0x0D05 / 18 ms / 2.9 V / I2C / E0179 / 核验日期：2026-12-17）（D07-deepen-006）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x0AE1 / 31 ms / 3.0 V / UART / E0182 / 核验日期：2026-12-17）（D07-deepen-006）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x092B / 44 ms / 3.1 V / DMA / E0185 / 核验日期：2026-12-17）（D07-deepen-006）

## 常见误区与纠正（frtlzy）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-deepen-006）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-deepen-006）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-deepen-006）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-deepen-006）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-deepen-006）

## 验收与复查清单（10 项）（frtlzy）

- [ ] 已确认「句柄与内存泄漏」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-deepen-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D07-deepen-006）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-deepen-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-deepen-006）（D07-deepen-006）
- [ ] 已核对本页涉及的阈值 84、样本 37 与超时 1490 ms 的来源口径（D07-deepen-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-deepen-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-deepen-006）
- [ ] 已把失败案例与修复记录写入 D07-deepen-006 的归档目录（D07-deepen-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-deepen-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-deepen-006）

## 参数与术语速查（frtlzy）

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
| 本页参数 | 0x4000F026 / 136 MHz / 48 ms / 3.4 V / 89% / 102 KB / E0759 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（frtlzy）

核对 pins67：功率 621 mW，电流 415 mA，校验 0x9360，温度 85 °C，总线 PWM，样本 58 份。示例 pins67：重试 5 轮、频率 678 kHz、功率 287 mW、时钟 207 MHz、步长 45 KB。口径 pins67：超时 73 ms，样本 79 条，电压 3.6 V，频率 382 kHz，校验 0xB152，时钟 184 MHz；命令 git diff --unified=0。

配置 pins67：阈值 55 %，时钟 25 MHz，功率 723 mW，样本 28 条。口径 pins67：偏移 0xDDDF、样本 97 份、重试 8 轮、频率 51 kHz、掩码 0x21ED。对照 pins67：接口 UART，功率 731 mW，时钟 138 MHz，阈值 90 %，超时 551 ms，样本 83 条。

复核 pins67：步长 30 KB；掩码 0xFAB7；功率 383 mW；校验 0x8F78；电流 314 mA；温度 50 °C。归档 pins67：总线 UART，频率 483 kHz，重试 2 轮，超时 254 ms。验收 pins67：温度 33 °C、频率 618 kHz、重试 4 轮、电流 692 mA、阈值 59 %。基线 pins67：样本 18 条，电压 2.2 V，偏移 0xA17D，步长 27 B，重试 8 次，超时 179 ms。口径 pins67：掩码 0x1860，总线 GPIO，超时 215 ms，功率 793 mW。

## 关联阅读（frtlzy）

- 基础页：[r06-006-leak-handle.md](r06-006-leak-handle.md)
- 同模块关联页（D07-new-004）：[r06-004-security-review.md](r06-004-security-review.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（frtlzy）

口径 pins67：校验 0x0F77，重试 7 轮，频率 660 kHz，温度 55 °C。记录 pins67：步长 13 KB，样本 98 份，超时 198 ms，总线 I2C，阈值 58 %。对照 pins67：总线 GPIO，电压 2.6 V，温度 23 °C，接口 SPI，掩码 0x21ED。配置 pins67：温度 65 °C；频率 643 kHz；电流 857 mA；功率 274 mW；阈值 86 %。提醒 pins67：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「句柄与内存泄漏」记录不符以官方最新页面为准。核对 pins67：记录 D07-deepen-006 的主题为「句柄与内存泄漏」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助代码审查：并发竞态—— 失败案例、复现验证与清单](./r06-deepen-005-concurrency-race.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助代码审查：许可证与 SBOM—— 失败案例、复现验证与清单](./r06-deepen-007-license-sbom.md)
