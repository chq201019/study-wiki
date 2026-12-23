---
title: "大 diff 拆分与审查清单流程——面向以太网 PHY的操作与验收"
description: "把网络相关大改动拆成可审小步，使用清单与 AI 辅助预审再人工裁决；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII)…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 大 diff 拆分与审查清单流程——面向以太网 PHY的操作与验收

「大 diff 拆分与审查清单流程——面向以太网 PHY的操作与验收」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-new-013）。本页按大 diff 拆分与审查清单流程组织：验收命令为 `git diff --stat && git diff --check`，通过标准为「diff 有摘要/风险/验证记录」，核验日期 2026-12-16；算例口径种子 8324 示例：帧长 52 B、CRC16=0xDF44、RSSI -59 dBm、退避 16 s、输入约 1644 token/输出约 284 token（示例单价折算 USD 0.000834）。

## 对象、参数与验收锚点：大 diff 拆分与审查清单流程——面向…（D07-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D07-new-013 |
| 主题焦点 | 把网络相关大改动拆成可审小步，使用清单与 AI 辅助预审再人工裁决；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) /… · 记录 D07-new-013 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D07-new-013 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D07-new-013 |
| 主验证命令 | `git diff --stat && git diff --check` · 记录 D07-new-013 |
| 验收指标 | diff 有摘要/风险/验证记录 · 记录 D07-new-013 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D07-new-013 |

## 故障现象与参数对照：大 diff 拆分与审查清单流程——面向以太…（D07-new-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D07-new-013） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8324 示例：帧长 52 B、CRC16=0xDF44、RSSI -59 dBm、退避 16 s、输入约 1644 token/输出约 284 token（示例单价折算 USD 0.000834） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-new-013 的版本、链接与复查周期 |

## 具体事实（10 项）（D07-new-013）

- **事实 1：** 单个 diff 建议 ≤400 行变更、单一目的；重构与功能改动分开提交。（D07-new-013）
- **事实 2：** 审查顺序：协议正确性/错误处理 → 资源与并发 → 安全与脱敏 → 测试与文档。（D07-new-013）
- **事实 3：** AI 预审只做线索发现，必须给出文件:行号证据并由人确认，不能直接凭模型结论通过。（D07-new-013）
- **事实 4：** 审查清单包含：日志可读、无密钥、超时/重试、抓包/测试证据、兼容旧版本。（D07-new-013）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D07-new-013）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D07-new-013）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D07-new-013）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D07-new-013）
- **事实 9：** 把网络相关大改动拆成可审小步，使用清单与 AI 辅助预审再人工裁决：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D07-new-013）
- **事实 10：** 种子 8324 示例：帧长 52 B、CRC16=0xDF44、RSSI -59 dBm、退避 16 s、输入约 1644 token/输出约 284 token（示例单价折算 USD 0.000834）（D07-new-013）

## 对象拆解与边界：大 diff 拆分与审查清单流程——面向…（D07-new-013）

「大 diff 拆分与审查清单流程——面向以太网 PHY的操作与验收」是 D07-new-013 的核心记录：对象以太网 PHY/RJ45 链路与 RMII，方法大 diff 拆分与审查清单流程，所有数值均标注来源/测试条件，种子 8324 示例：帧长 52 B、CRC16=0xDF44、RSSI -59 dBm、退避 16 s、输入约 1644 token/输出约 284 token（示例单价折算 USD 0.000834）。（记录 S8324-3778/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 ESP-IDF Ethernet 文档的版本与访问日期。（记录 S8324-3778/2）

本页证据要求写明：把网络相关大改动拆成可审小步，使用清单与 AI 辅助预审再人工裁决：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D07-new-013），并据此记录 S8324-3778。本页证据要求写明：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B），并据此记录 S8324-3778。复核 D07-new-013 时逐字确认：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms（S8324-3778）。

面向以太网 PHY/RJ45 链路与 RMII，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；若偏差超阈值，按 D07-new-013 的步骤回退（S8324-3778）。从以太网 PHY/RJ45 链路与 RMII 的观测点出发，典型故障现象：link up 但 ping 不通；D07-new-013 的复跑结果记入 S8324-3778。记录 D07-new-013/S8324-3778 的示例参数：52 B 帧、0xDF44 校验、-59 dBm、16 s 退避、1644/284 token（USD 0.000834）。

执行顺序采用单变量：先记录基线 `git diff --stat && git diff --check`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「大 diff 拆分与审查清单流程——面向以太网 PHY的操作与验收」）。（记录 S8324-3778/3） 本页 D07-new-013 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8324-3778/4）

现场记录要点：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full；填写时附上 D07-new-013 与编号 S8324-3778。面向以太网 PHY/RJ45 链路与 RMII，日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d；若偏差超阈值，按 D07-new-013 的步骤回退（S8324-3778）。对 D07-new-013 的验收而言，大 diff 难以逐行核对；核对通过后登记 S8324-3778。编号 S8324-3778（D07-new-013）的算例条件：CRC16=0xDF44，帧长 52 B，信号 -59 dBm，重试退避 16 s，预算 1644+284 token（USD 0.000834）。

D07-new-013 记录的对象为以太网 PHY/RJ45 链路与 RMII，主验证命令 `git diff --stat && git diff --check`；本文用大 diff 拆分与审查清单流程组织事实、操作与反例，种子 8324 示例：帧长 52 B、CRC16=0xDF44、RSSI -59 dBm、退避 16 s、输入约 1644 token/输出约 284 token（示例单价折算 USD 0.000834）。（记录 S8324-3778/5） 编号 S8324-3778（D07-new-013）的算例条件：CRC16=0xDF44，帧长 52 B，信号 -59 dBm，重试退避 16 s，预算 1644+284 token（USD 0.000834）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑（补充：见「大 diff 拆分与审查清单流程——面向以太网 PHY的操作与验收」）。（记录 S8324-3778/6）

对 D07-new-013 的验收而言，diff 有摘要/风险/验证记录；核对通过后登记 S8324-3778。结合以太网 PHY/RJ45 链路与 RMII 的现场条件，先让代理输出改动摘要与风险点（带路径行号）；在 D07-new-013 中以 `git diff --stat && git diff --check` 复验并登记 S8324-3778。对 D07-new-013 的验收而言，运行 CI 单测/静态检查/协议回放；核对通过后登记 S8324-3778。

## 操作要点（8 条）（D07-new-013）

1. **范围与完成定义。** 处理「大 diff 拆分与审查清单流程——面向以太网 PHY的操作与验收」时先固定完成定义：以 `git diff --stat && git diff --check` 复跑并满足「diff 有摘要/风险/验证记录」，改动范围限定在以太网 PHY/RJ45 链路与 RMII，不顺手修改无关模块。记录 D07-new-013：对象以太网 PHY/RJ45 链路与 RMII，方法大 diff 拆分与审查清单流程，验收命令 `git diff --stat && git diff --check`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Ethernet 文档，噪声日志先裁剪并保留行号。本页输入标识 review-diff-workflow，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 8324 示例：帧长 52 B、CRC16=0xDF44、RSSI -59 dBm、退避 16 s、输入约 1644 token/输出约 284 token（示例单价折算 USD 0.000834）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D07-new-013：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `git diff --stat && git diff --check` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D07-new-013：先执行 `git diff --stat && git diff --check` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D07-new-013）：diff 有摘要/风险/验证记录；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：AI 预审漏掉跨文件副作用；次级风险：大 diff 难以逐行核对。两者都应写成反例/失败注入并加入回归集。反例记录（D07-new-013）：AI 预审漏掉跨文件副作用；次级风险大 diff 难以逐行核对。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D07-new-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D07-new-013）：下次重跑 `git diff --stat && git diff --check`，更新来源日期与遗留项清单。

## 可执行示例与模板（D07-new-013）

以下命令按以太网 PHY/RJ45 链路与 RMII 与大 diff 拆分与审查清单流程的路径改写后执行，输出与版本需保存到证据目录（记录 D07-new-013）。

```bash
git diff --stat && git diff --check
git diff -U5 -- src/network/ | head -200
pytest -q && ruff check .
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 8324 示例：帧长 52 B、CRC16=0xDF44、RSSI -59 dBm、退避 16 s、输入约 1644 token/输出约 284 token（示例单价折算 USD 0.000834）
sha256sum evidence_D07-new-013.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-new-013）

```json
{
  "topic": "review-diff-workflow",
  "domain": "eth-phy",
  "steps": [
    "先让代理输出改动摘要与风险点（带路径行号）。",
    "按清单逐项人工核对关键路径。"
  ],
  "checks": [
    "diff 有摘要/风险/验证记录",
    "阻断项全部关闭",
    "CI 通过且有人签核"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D07-new-013）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「大 diff 拆分与审查清单流程——面向以太网…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「大 diff 拆分与审查清单流程——面向以太网…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「大 diff 拆分与审查清单流程——面向以太网…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「大 diff 拆分与审查清单流程——面向以太网…」核对：diff 有摘要/风险/验证记录 | 是否满足「diff 有摘要/风险/验证记录」 | 命令 `git diff --stat && git diff --check` 输出/日志 | 通过 / 需复核（D07-new-013） |
| 检查维度 5 | 「大 diff 拆分与审查清单流程——面向以太网…」核对：阻断项全部关闭 | 是否满足「阻断项全部关闭」 | 命令 `git diff --stat && git diff --check` 输出/日志 | 通过 / 需复核（D07-new-013） |

## 时间窗口与预算（D07-new-013）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1644 token / 输出约 284 token | 按示例单价折算 USD 0.000834；种子 8324 示例：帧长 52 B、CRC16=0xDF44、RSSI -59 dBm、退避 16 s、输入约 1644 token/输出约 284 token（示例单价折算 USD 0.000834） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -59 dBm，帧长 52 B，CRC16=0xDF44 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-new-013 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D07-new-013）

- **误区 1：** 把「AI 预审漏掉跨文件副作用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-new-013）。纠正：大 diff 难以逐行核对（记录 D07-new-013）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D07-new-013）。纠正：只检查风格不检查协议错误（记录 D07-new-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖大 diff 难以逐行核对，必须保留失败输出与 diff（D07-new-013）。纠正：审查意见无行号无法定位（记录 D07-new-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8324 示例：帧长 52 B、CRC16=0xDF44、RSSI -59 dBm、退避 16 s、输入约 1644 token/输出约 284 token（示例单价折算 USD 0.000834） 仅作口径说明，上板需仪器与环境记录（D07-new-013）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D07-new-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-new-013）。纠正：PHY 地址 strap 冲突（记录 D07-new-013）。

## 交付前自查（D07-new-013）

- [ ] diff 有摘要/风险/验证记录（D07-new-013）
- [ ] 阻断项全部关闭（D07-new-013）
- [ ] CI 通过且有人签核（D07-new-013）
- [ ] 审查耗时与缺陷密度可统计（D07-new-013）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D07-new-013）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D07-new-013）
- [ ] 已保存 `git diff --stat && git diff --check` 的原始输出、退出码与版本/日期（2026-12-16）（D07-new-013）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D07-new-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-new-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-new-013）

## 相关条目（D07-new-013）

- 同模块关联：[r05-011-review-error-handling.md](r05-011-review-error-handling.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与核验日期（D07-new-013）

以下来源用于「大 diff 拆分与审查清单流程——面向以太网…」 口径核对（记录 D07-new-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-013）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-013）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-013）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-013）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-013）

---

**上一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖审查](./r05-012-review-test-coverage.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MQTT QoS/遗嘱/重连代码审查：以太网 PHY 实战——跨工具同任务对照](./r05-deepen-001-review-mqtt-qos-cross-tool.md)
