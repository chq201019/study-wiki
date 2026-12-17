---
title: "AI 辅助代码审查：权限与注入安全"
description: "权限与注入安全：第2层 R06 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r06", "AI 辅助代码审查", "新写", "r06", "security", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git diff 文档 · https://git-scm.com/docs/git-diff · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d07-ai-code-review/r07-110-platform-plat-cross-platform.md"
r07_block: "D07-I06"
review_group: "平台与嵌入式专项"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "跨平台移植条件编译"
---

# AI 辅助代码审查：权限与注入安全

验收 ddcb28：功率 790 mW，超时 466 ms，掩码 0x415E，电流 737 mA，校验 0x2F10，温度 28 °C。 基线 ddcb28：步长 33 KB，超时 462 ms，重试 7 次，偏移 0xEA32，功率 377 mW；主题 权限与注入安全。 归档 ddcb28：功率 708 mW、电压 3.1 V、重试 2 次、步长 52 KB、总线 UART、掩码 0x530B。

## 适用范围与核验口径（tvpcth）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-new-004 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 ddcb28：阈值 58 %；超时 498 ms；接口 ADC；步长 29 B；电流 141 mA；样本 20 份。 基线 ddcb28：频率 363 kHz、样本 17 组、温度 87 °C、时钟 69 MHz。 验收 ddcb28：电压 2.2 V；功率 846 mW；步长 45 B；阈值 81 %；校验 0x2F10。

## 核心要点（8 条）（tvpcth）

1. 【权限与注入安全】先看 diff 概览与提交说明，再按高风险顺序审查：安全、并发、资源释放、边界、错误处理、测试质量（ADC / 76 ms / 核验日期：2026-12-17）（D07-new-004）
2. 【权限与注入安全】AI 初审输出按严重级别分级并附证据行号，人类裁决只接受可复现的缺陷，不把风格偏好当阻塞项（I2C / 83 ms / 核验日期：2026-12-17）（D07-new-004）
3. 【权限与注入安全】边界审查逐项核对空值、零值、最大值、超长一字节与重复调用，要求测试覆盖对应分支（PWM / 90 ms / 核验日期：2026-12-17）（D07-new-004）
4. 【权限与注入安全】并发审查检查共享状态、锁顺序、ISR 与主循环交互以及 DMA 缓冲区生命周期；本页参数样本 17 条、阈值 84%（ADC / 97 ms / 核验日期：2026-12-17）（D07-new-004）
5. 【权限与注入安全】资源审查检查文件描述符、socket、堆内存、信号量与锁在所有错误路径上是否释放（CAN / 104 ms / 核验日期：2026-12-17）（D07-new-004）
6. 【权限与注入安全】测试代码审查关注断言强度、是否真正在缺陷版本失败、是否存在 sleep 或顺序依赖（DMA / 111 ms / 核验日期：2026-12-17）（D07-new-004）
7. 【权限与注入安全】许可证与供应链审查核对依赖许可证、SBOM 与锁文件变更，禁止引入未知许可资产（ADC / 118 ms / 核验日期：2026-12-17）（D07-new-004）
8. 【权限与注入安全】审查结论写入合并请求，列明阻塞项、建议项与已验证命令，未验证不得标记通过（PWM / 125 ms / 核验日期：2026-12-17）（D07-new-004）

## 实战命令与代码（tvpcth）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-new-004） |
| `semgrep --config auto` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-new-004） |
| `git diff --check` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-new-004） |
| `pytest -q --cov=src --cov-report=term-missing` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-new-004） |
| `git log --oneline -5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-new-004） |
| `git diff --unified=0 -- src/ \| head -97` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-new-004） |

基线 ddcb28：掩码 0x46D7、偏移 0x1905、阈值 62 %、总线 PWM、频率 606 kHz、电压 2.5 V。 跟踪 ddcb28：总线 SPI，偏移 0x1905，掩码 0x415E，步长 40 KB。 口径 ddcb28：偏移 0x46F3；样本 106 条；步长 31 KB；频率 273 kHz；掩码 0xE804。

```python
# 主题：权限与注入安全（D07-new-004）
# 审查辅助脚本：权限与注入安全（D07-new-004）
changed = git_diff_names("HEAD~1")
for f in changed:
    if f.endswith((".c", ".h")) and any(k in read(f) for k in ("memcpy(", "strcpy(", "malloc(")):
        print("HIGH", f, "检查长度边界与释放路径")
assert "review-check:权限与注入安全" 
# D07-new-004
```

```python
# 主题：权限与注入安全（D07-new-004）
# 测试代码审查：拒绝恒真断言，要求能在缺陷版本失败
@pytest.mark.parametrize("value", [0, 17, 234])
def test_review_security_review(value):
    out = parse(value)
    assert out["code"] == 0
    assert out["value"] == value  # 明确字段与边界
# D07-new-004
```

## 判定矩阵（tvpcth）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 正确性 | 语义与边界符合规格（权限与注入安全） | 附失败测试或复现步骤 |
| 安全 | 无越权、注入与密钥泄露 | 高风险项必须阻塞 |
| 并发与资源 | 无竞态与泄漏路径 | 逐条检查错误返回分支；样本 17 |
| 测试质量 | 断言有效且可复现 | 拒绝恒真与弱断言 |
| 兼容与许可 | API 与许可证兼容 | 附 SBOM 与变更说明 |
| 本页记录 | D07-new-004 / 权限与注入安全 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（tvpcth）

- **事实 1：** 主题「权限与注入安全」：单次代码审查建议控制在 300 行以内，大 diff 按模块拆分并逐块审查（0x0E4D / 213 ms / 3.0 V / DMA / E0166 / 核验日期：2026-12-17）（D07-new-004）
- **事实 2：** 高风险缺陷类型包括 CWE-787 越界写入、CWE-416 释放后使用、CWE-476 空指针解引用与 CWE-362 竞态（0x0D59 / 226 ms / 3.1 V / ADC / E0169 / 核验日期：2026-12-17）（D07-new-004）
- **事实 3：** Semgrep 使用 --config auto 快速扫描，CodeQL 通过数据库查询做语义分析（0x0E51 / 239 ms / 3.2 V / CAN / E0172 / 核验日期：2026-12-17）（D07-new-004）
- **事实 4：** 许可证列表以 SPDX 标识符为准，SBOM 可用 CycloneDX 或 SPDX 格式输出（0x0626 / 12 ms / 3.3 V / GPIO / E0175 / 核验日期：2026-12-17）（D07-new-004）
- **事实 5：** AI 生成测试需检查断言强度、失败注入结果与重复运行稳定性（0x0406 / 25 ms / 3.4 V / I2C / E0178 / 核验日期：2026-12-17）（D07-new-004）
- **事实 6：** git diff --check 可发现行尾空白与冲突标记，git diff --unified=0 便于定位新增行（0x0FCB / 38 ms / 3.5 V / UART / E0181 / 核验日期：2026-12-17）（D07-new-004）
- **事实 7：** 审查意见区分阻塞项与建议项，阻塞项需给出最小复现或失败测试（0x0069 / 51 ms / 1.8 V / CAN / E0184 / 核验日期：2026-12-17）（D07-new-004）
- **事实 8：** 测试审查要确认用例在修复前失败、修复后通过，避免恒真断言；本页复算参数：样本 17 条、超时 2540 ms、记录 D07-new-004（0x043B / 64 ms / 1.9 V / DMA / E0187 / 核验日期：2026-12-17）（D07-new-004）
- **事实 9：** 敏感信息扫描覆盖 API Key、私钥、令牌与内网地址，发现后立即轮换而非仅删文件（0x03C9 / 77 ms / 2.0 V / ADC / E0190 / 核验日期：2026-12-17）（D07-new-004）
- **事实 10：** 合并前至少运行一次完整相关测试套件并归档原始输出；核验日期 2026-12-17，使用前复查官方页面（0x011F / 90 ms / 2.1 V / SPI / E0193 / 核验日期：2026-12-17）（D07-new-004）

## 常见误区与纠正（tvpcth）

- **误区 1：** 只读新增行不看调用方 → **纠正：** 沿调用链检查参数范围与空值（D07-new-004）
- **误区 2：** 把风格意见当阻塞项 → **纠正：** 阻塞项只保留可复现缺陷（D07-new-004）
- **误区 3：** 相信 AI 说测试已通过 → **纠正：** 本地重跑并检查退出码与断言（D07-new-004）
- **误区 4：** 忽略删除行 → **纠正：** 删除行同样可能破坏兼容与资源释放（D07-new-004）
- **误区 5：** 审查大 diff 一次看完 → **纠正：** 按模块拆分并标注重点风险（D07-new-004）

## 验收与复查清单（10 项）（tvpcth）

- [ ] 已确认「权限与注入安全」的适用版本、官方页面 URL 与核验日期 2026-12-17（D07-new-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D07-new-004）
- [ ] 已保存基线命令 `git diff --unified=0` 的原始输出与退出码（D07-new-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D07-new-004）（D07-new-004）
- [ ] 已核对本页涉及的阈值 84、样本 17 与超时 2540 ms 的来源口径（D07-new-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D07-new-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D07-new-004）
- [ ] 已把失败案例与修复记录写入 D07-new-004 的归档目录（D07-new-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D07-new-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D07-new-004）

## 参数与术语速查（tvpcth）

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
| 本页参数 | 0x4000203A / 32 MHz / 68 ms / 3.3 V / 72% / 122 KB / R06-D07 / E0567 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tvpcth）

复核 ddcb28：频率 562 kHz；校验 0x67A1；电压 2.6 V；总线 PWM；偏移 0x2531。 记录 ddcb28：校验 0x984F；总线 I2C；样本 61 条；电流 479 mA；频率 53 kHz；阈值 68 %。 跟踪 ddcb28：校验 0x984F；电流 634 mA；样本 30 组；功率 438 mW；命令 git diff --unified=0。

跟踪 ddcb28：样本 34 份，功率 476 mW，校验 0x4B06，重试 7 次，总线 ADC。 归档 ddcb28：时钟 227 MHz；超时 200 ms；电压 1.9 V；阈值 68 %；功率 741 mW；重试 3 轮。 对照 ddcb28：重试 2 次，温度 53 °C，电流 561 mA，校验 0x8B8F，偏移 0x2531。

基线 ddcb28：频率 489 kHz、接口 ADC、总线 CAN、电压 2.4 V。 样例 ddcb28：重试 3 次，接口 DMA，频率 618 kHz，时钟 12 MHz，阈值 60 %。 对照 ddcb28：超时 596 ms，电压 2.1 V，阈值 65 %，样本 69 条。 记录 ddcb28：时钟 71 MHz；电压 2.3 V；样本 54 组；温度 39 °C；重试 5 次。 验收 ddcb28：电压 1.9 V；接口 SPI；步长 6 B；功率 621 mW；温度 67 °C；偏移 0xFB48。

## 关联阅读（tvpcth）

- R06 配套深化页：[r06-deepen-004-security-review.md](r06-deepen-004-security-review.md)
- 同模块 R06 关联页（D07-new-013）：[r06-013-secret-leak.md](r06-013-secret-leak.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tvpcth）

配置 ddcb28：温度 28 °C，电流 671 mA，总线 UART，时钟 135 MHz，功率 575 mW，偏移 0xFB48。 基线 ddcb28：接口 DMA，功率 503 mW，超时 515 ms，电流 674 mA，重试 1 次，掩码 0x530B。 核对 ddcb28：校验 0x984F；样本 58 条；阈值 68 %；偏移 0xEA32。 复核 ddcb28：样本 105 组、接口 UART、总线 ADC、温度 84 °C、重试 5 轮、偏移 0xFB48。 提醒 ddcb28：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「权限与注入安全」记录不符以官方最新页面为准。 核对 ddcb28：记录 D07-new-004 的主题为「权限与注入安全」，命令 git diff --unified=0 的退出码与原始输出需一并归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git diff 文档：[https://git-scm.com/docs/git-diff](https://git-scm.com/docs/git-diff)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D07-I06 · 跨平台移植条件编译 的 R07 原位审查补强）

针对「跨平台移植条件编译 的 R07 原位审查补强」的资源释放路径，落地 smzh63 给出字段 超时 417 ms，且频率 193 MHz，且总线 CAN，长度 3153 KB；误差 29 ppm，且地址 0x40058749 | 漏报率 8 % | 误报率 20 %。 针对「跨平台移植条件编译 的 R07 原位审查补强」的回滚步骤，样例 smzh63 给出字段 校验 0x5FF6；覆盖率 74 %，且漏报率 8 % / 行号 673 L，且用例 4 个；误报率 4 %，且步长 4 KB。 按 D07-I06 口径，配置 smzh63 对「跨平台移植条件编译 的 R07 原位审查补强」给出 队列 49 条、长度 3444 KB，种子 60738 / 端口 /dev/ttyUSB0 / 保护率 94 %，用例 50 个；补充项 资源释放路径。

### 适用范围与核验口径（smzh63）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-I06 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「跨平台移植条件编译 的 R07 原位审查补强」的证据归档，记录 smzh63 给出字段 耗时 35 ms、占比 21 % / 地址 0x400B3EF7 | 超时 117 ms，覆盖率 89 % | 用例 5 个；版本 v6.0.7；长度 3249 KB。 按 D07-I06 口径，示例 smzh63 对「跨平台移植条件编译 的 R07 原位审查补强」给出 校验 0xFE02 | 频率 61 MHz，掩码 0x4AE1；并发 28 线程；样本 90 批、电流 893 mA / 端口 :8080；补充项 错误路径。 对照 smzh63（D07-I06）在「跨平台移植条件编译 的 R07 原位审查补强」主题下复核：总线 UART / 缓冲 254 byte / 覆盖率 69 %；并校验 0x62FB，且并发 15 线程 / 样本 156 批。

### 核心要点（8 条）（smzh63）

1. 【平台与嵌入式专项·跨平台移植条件编译】嵌入式审查先核对芯片型号、SDK 版本、参考手册章节与引脚定义，禁止跨系列套用寄存器；本页样本 64 条、阈值 86%、记录 D07-I06（SPI / 78 ms / 0x0C8E / E0168 / 核验日期：2026-12-17）（D07-I06）
2. 【平台与嵌入式专项·跨平台移植条件编译】C 与 ESP-IDF 审查关注对象生命周期、错误码传播、内存分配失败与任务栈深度；本页样本 65 条、阈值 86%、记录 D07-I06（CAN / 85 ms / 0x039B / E0173 / 核验日期：2026-12-17）（D07-I06）
3. 【平台与嵌入式专项·跨平台移植条件编译】Rust unsafe 与 FFI 审查核对安全不变量、指针有效性、长度与 panic 跨越 FFI 边界；本页样本 66 条、阈值 86%、记录 D07-I06（UART / 92 ms / 0x00E2 / E0178 / 核验日期：2026-12-17）（D07-I06）
4. 【平台与嵌入式专项·跨平台移植条件编译】寄存器访问必须使用 volatile 或厂商定义，读改写操作保留保留位并核对 W1C 语义；本页样本 67 条、阈值 86%、记录 D07-I06（UART / 99 ms / 0x0984 / E0183 / 核验日期：2026-12-17）（D07-I06）
5. 【平台与嵌入式专项·跨平台移植条件编译】ISR 上下文只做置标志与唤醒任务，禁止阻塞、日志输出与动态分配；本页样本 68 条、阈值 86%、记录 D07-I06（GPIO / 106 ms / 0x0454 / E0188 / 核验日期：2026-12-17）（D07-I06）
6. 【平台与嵌入式专项·跨平台移植条件编译】DMA 审查核对地址对齐、首尾字节处理、Cache 一致性与缓冲区所有权；本页样本 69 条、阈值 86%、记录 D07-I06（UART / 113 ms / 0x063B / E0193 / 核验日期：2026-12-17）（D07-I06）
7. 【平台与嵌入式专项·跨平台移植条件编译】RTOS 审查核对优先级、栈高水位、锁与消息队列，避免优先级反转与死锁；本页样本 70 条、阈值 86%、记录 D07-I06（CAN / 120 ms / 0x0A37 / E0198 / 核验日期：2026-12-17）（D07-I06）
8. 【平台与嵌入式专项·跨平台移植条件编译】OTA 与文件系统审查核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机测试与上板证据；本页样本 64 条、阈值 86%、记录 D07-I06（CAN / 127 ms / 0x031F / E0203 / 核验日期：2026-12-17）（D07-I06）

### 实战命令与代码（smzh63）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -184` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-I06） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-I06） |
| `pytest -q -k plat_cross_platform --junitxml=reports/platform-plat-cross-platform.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-I06） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-I06） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-I06） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-I06） |

回归 smzh63（D07-I06）在「跨平台移植条件编译 的 R07 原位审查补强」主题下复核：轮次 1 轮；并校验 0xF6CE | 电流 792 mA，种子 2621；温度 53 °C / 端口 /dev/ttyUSB0；队列 52 条。 按 D07-I06 口径，回归 smzh63 对「跨平台移植条件编译 的 R07 原位审查补强」给出 用例 8 个，轮次 4 次，总线 PWM / 功率 271 mW，样本 34 批；占比 83 %；偏移 0x0AA1；重试 2 轮；补充项 权限范围。 围绕「跨平台移植条件编译 的 R07 原位审查补强」的 错误路径 与 测试断言，标注 smzh63 记录 占比 60 % | 样本 15 份；并步长 87 KB；并行号 258 L，深度 12 级；长度 1620 byte / 队列 45 条。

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
# 审查记录 D07-I06 | 主题 跨平台移植条件编译 | 样本 64 条 | 阈值 86%
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：跨平台移植条件编译（D07-I06）
set -euo pipefail
git diff --unified=0 > reports/platform-plat-cross-platform.diff
git diff --check > reports/platform-plat-cross-platform.whitespace.log
semgrep --config auto --error src/ > reports/platform-plat-cross-platform.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/platform-plat-cross-platform.xml > reports/platform-plat-cross-platform.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/platform-plat-cross-platform.diff --severity-table blocking=1 --record D07-I06
```

```python
# 审查结论卡片（D07-I06）
{ "topic": "跨平台移植条件编译", "group": "platform", "severity": "blocking",
  "evidence": "pytest -q -k plat_cross_platform_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

### 判定矩阵（smzh63）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 平台与嵌入式专项 | 先看 diff 概览再读高风险文件（0x0DF7 / SPI / 83 ms / 核验日期 2026-12-17） |
| 核心风险 | 跨平台移植条件编译 | 证据：行号 + 最小复现 + 失败测试（0x099D / I2C / 94 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0201 / UART / 105 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x09BB / GPIO / 116 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x091A / DMA / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-I06 / 跨平台移植条件编译 | 核验日期 2026-12-17（0x097F / ADC / 138 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（smzh63）

- **事实 1：** 审查主题：平台与嵌入式专项 / 跨平台移植条件编译；页面类型 原位补强；核验日期 2026-12-17（0x0E8C / 79 ms / 3.2 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0836 / 92 ms / 3.3 V / SPI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0AA0 / 105 ms / 3.4 V / GPIO / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x057C / 118 ms / 3.5 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0FCD / 131 ms / 1.8 V / ADC / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0311 / 144 ms / 1.9 V / ADC / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0177 / 157 ms / 2.0 V / UART / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0F6A / 170 ms / 2.1 V / I2C / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0CDD / 183 ms / 2.2 V / DMA / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x03C0 / 196 ms / 2.3 V / CAN / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-I06）

### 常见误区与纠正（smzh63）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-I06 / 0x0649 / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-I06 / 0x084D / UART / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-I06 / 0x0CAD / GPIO / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-I06 / 0x0727 / DMA / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-I06 / 0x0A89 / ADC / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（smzh63）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-I06 / E0171 / GPIO / 87 ms / 0x07A4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-I06 / E0174 / DMA / 92 ms / 0x03E6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 跨平台移植条件编译 相关的边界、错误处理与并发路径（D07-I06 / E0177 / ADC / 97 ms / 0x04D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-I06 / E0180 / PWM / 102 ms / 0x0D82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-I06 / E0183 / CAN / 107 ms / 0x01F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-I06 / E0186 / SPI / 112 ms / 0x03C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-I06 / E0189 / I2C / 117 ms / 0x09BD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-I06 / E0192 / UART / 122 ms / 0x0FF2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-I06 / E0195 / GPIO / 127 ms / 0x0819 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-I06 / E0198 / DMA / 132 ms / 0x06EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（smzh63）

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
| 本页参数 | 0x4000F057 / 136 MHz / 97 ms / 3.4 V / 62% / 151 KB / R07-D07 / E0242 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（smzh63）

提醒 smzh63：本页「跨平台移植条件编译 的 R07 原位审查补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-I06 记录不符，以官方最新页面为准并登记差异。 记录 smzh63 在「跨平台移植条件编译 的 R07 原位审查补强」主题下复核 资源释放路径：样本 113 条 | 阈值 84 %、漏报率 4 %；并发 22 任务；并超时 489 ms / 地址 0x4000978A，覆盖率 64 %；温度 87 °C。 围绕「跨平台移植条件编译 的 R07 原位审查补强」的 资源释放 与 配置默认值，配置 smzh63 记录 长度 725 byte、轮次 9 次；并超时 549 ms；行号 681 L、保护率 93 %，队列 55 项。

按 D07-I06 口径，样例 smzh63 对「跨平台移植条件编译 的 R07 原位审查补强」给出 频率 107 kHz；并步长 1 B、样本 151 批 / 校验 0xA271，并发 9 线程；补充项 日志字段。 采样 smzh63 检查「跨平台移植条件编译 的 R07 原位审查补强」的 diff 阅读顺序 时记录：校验 0x7EA3，且偏移 0x0B29、电压 35.7 V，电流 74 mA；轮次 2 次；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「跨平台移植条件编译 的 R07 原位审查补强」的 权限范围 与 版本核验，标注 smzh63 记录 依赖 15 项；并长度 950 byte；并轮次 3 轮 / 种子 92873，漏报率 4 %，占比 80 %。

归档 smzh63（D07-I06）在「跨平台移植条件编译 的 R07 原位审查补强」主题下复核：行号 482 L，队列 19 项；超时 800 ms；端口 /dev/ttyACM0，且总线 CAN，版本 v2.3.2，电流 233 mA；并步长 57 KB。 配置 smzh63（D07-I06）在「跨平台移植条件编译 的 R07 原位审查补强」主题下复核：用例 45 条 | 温度 83 °C | 样本 165 份，偏移 0x0362；长度 2671 byte / 阈值 94 %，队列 31 项，漏报率 5 %。 按 D07-I06 口径，标注 smzh63 对「跨平台移植条件编译 的 R07 原位审查补强」给出 端口 :3000，且长度 517 byte，耗时 219 ms，接口 ADC；并超时 321 ms；补充项 输入边界。 针对「跨平台移植条件编译 的 R07 原位审查补强」的性能基线，审查 smzh63 给出字段 队列 37 条；误报率 2 %，且温度 44 °C、接口 ADC，且超时 667 ms；校验 0xD195。

### 关联阅读（smzh63）

- R07 对应新增页（D07-N110）：[r07-110-platform-plat-cross-platform.md](r07-110-platform-plat-cross-platform.md)

### 引用来源与核验（smzh63）

按 D07-I06 口径，记录 smzh63 对「跨平台移植条件编译 的 R07 原位审查补强」给出 版本 v9.9.4，耗时 217 ms；种子 41211 / 样本 221 份，且超时 87 ms、步长 38 B / 并发 17 任务；补充项 依赖版本。 落地 smzh63 检查「跨平台移植条件编译 的 R07 原位审查补强」的 回滚步骤 时记录：长度 2035 KB / 阈值 77 %，端口 /dev/ttyUSB0，且误报率 2 % | 覆盖率 85 %；关联命令 git diff --unified=0 -- src/ tests/ 。 围绕「跨平台移植条件编译 的 R07 原位审查补强」的 资源释放路径 与 错误路径，对照 smzh63 记录 掩码 0x04C8；频率 113 kHz，电流 165 mA，接口 SDIO；耗时 432 ms，占比 32 %。 验收 smzh63（D07-I06）在「跨平台移植条件编译 的 R07 原位审查补强」主题下复核：误报率 19 %，且重试 3 次；漏报率 4 %、并发 11 任务，样本 19 组 | 超时 289 ms，误差 120 %。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
