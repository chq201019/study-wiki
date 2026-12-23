---
title: "深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志"
description: "模型路由、上下文窗口与长日志：围绕「以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-074-git-bisect-eth-phy.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志

「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-074）。本页按 Git Bisect 二分定位组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「找到最近可用的 good 标签/提交与当前 bad 提交（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」）。」，核验日期 2026-12-16；算例口径种子 2263 示例：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（示例单价折算 USD 0.00091）。

## 场景事实卡：深化：以太网 PHY/RJ45 链路与…（D05-deepen-074）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-deepen-074 |
| 主题焦点 | 模型路由、上下文窗口与长日志：围绕「以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网… · 记录 D05-deepen-074 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-deepen-074 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-deepen-074 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-deepen-074 |
| 验收指标 | 找到最近可用的 good 标签/提交与当前 bad 提交。· 记录 D05-deepen-074 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-deepen-074 |

## 参数、时序与日志速查：深化：以太网 PHY/RJ45 链路与…（D05-deepen-074）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D05-deepen-074） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2263 示例：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（示例单价折算 USD 0.00091） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-074 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-074）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-deepen-074）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-deepen-074）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-deepen-074）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-deepen-074）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-074）
- **事实 6：** git bisect start；git bisect bad <当前>；git bisect good <基线> 后每轮检出中点版本验证。（D05-deepen-074）
- **事实 7：** 自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-deepen-074）
- **事实 8：** 验证脚本应在失败时保存日志与 pcap，并对编译/烧录超时返回 125 而非误判。（D05-deepen-074）
- **事实 9：** 二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-deepen-074）
- **事实 10：** 种子 2263 示例：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（示例单价折算 USD 0.00091）（D05-deepen-074）

## 适用场景与风险边界：深化：以太网 PHY/RJ45 链路与…（D05-deepen-074）

页面 D05-deepen-074 以以太网 PHY/RJ45 链路与 RMII 为中心，不做范围外改动；主线 Git Bisect 二分定位，种子 2263 示例：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（示例单价折算 USD 0.00091）。（记录 S2263-4472/1） 风险前置检查：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；同时避免 PHY 地址 strap 冲突。两项都要写成失败注入或回归用例（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」）。（记录 S2263-4472/2）

工作底稿里应保留这一条：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（D05-deepen-074 / S2263-4472）（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」）。在 D05-deepen-074 的核查（编号 S2263-4472）中，编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。工作底稿里应保留这一条：查看该提交 diff 与测试，修复并在同用例上回归（D05-deepen-074 / S2263-4472）（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」）。

针对 Git Bisect 二分定位的落地：RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-deepen-074）；把 D05-deepen-074 的判定结果写入 S2263-4472（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」）。针对 Git Bisect 二分定位的落地：PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-deepen-074）；把 D05-deepen-074 的判定结果写入 S2263-4472（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」）。记录 D05-deepen-074/S2263-4472 的示例参数：111 B 帧、0xBBA7 校验、-48 dBm、8 s 退避、1183/463 token（USD 0.00091）。

如果 ESP-IDF Ethernet 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」）。（记录 S2263-4472/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S2263-4472/4）

复核 D05-deepen-074 时逐字确认：以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-074）（S2263-4472）。面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：自动化 bisect 用 git bisect run ./verify.sh，脚本退出 125 表示跳过、0 表示 good、1 表示 bad。（D05-deepen-074），与 S2263-4472 对应的日志/抓包时间窗一并归档（D05-deepen-074）。现场记录要点：二分前固定工具链与依赖锁定（Cargo.lock/package-lock/idf component lock）。（D05-deepen-074）；填写时附上 D05-deepen-074 与编号 S2263-4472。本页 D05-deepen-074 的种子算例（S2263-4472）：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（USD 0.00091）。

「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由…」是 D05-deepen-074 的核心记录：对象以太网 PHY/RJ45 链路与 RMII，方法 Git Bisect 二分定位，所有数值均标注来源/测试条件，种子 2263 示例：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（示例单价折算 USD 0.00091）。（记录 S2263-4472/5） 记录 D05-deepen-074/S2263-4472 的示例参数：111 B 帧、0xBBA7 校验、-48 dBm、8 s 退避、1183/463 token（USD 0.00091）。记录 D05-deepen-074 的下一步：按 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 复跑并保存输出；若仍失败，把 RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大写成最小反例。（记录 S2263-4472/6）

现场核对项（D05-deepen-074）：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B），同时保留 S2263-4472 的原始输出。另一条可核验信息：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D05-deepen-074 / S2263-4472）（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」）。现场核对项（D05-deepen-074）：典型故障现象：link down（carrier=0），同时保留 S2263-4472 的原始输出。

## 核心操作要点（8 条）（D05-deepen-074）

1. **范围与完成定义。** 「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由…」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法 Git Bisect 二分定位，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-074：对象以太网 PHY/RJ45 链路与 RMII，方法 Git Bisect 二分定位，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 git-bisect-eth-phy-routing-context，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 2263 示例：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（示例单价折算 USD 0.00091）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-074：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-074：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-074）：找到最近可用的 good 标签/提交与当前 bad 提交。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-074）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-074）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-074）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D05-deepen-074）

以下命令按以太网 PHY/RJ45 链路与 RMII 与 Git Bisect 二分定位的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-074）（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册——模型路由、上下文窗口与长日志」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# Git Bisect 二分定位 记录：找到最近可用的 good 标签/提交与当前 bad 提交。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2263 示例：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（示例单价折算 USD 0.00091）
sha256sum evidence_D05-deepen-074.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-074）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：找到最近可用的 good 标签/提交与当前 bad 提交。；编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。
```

## 判定矩阵与证据（D05-deepen-074）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：找到最近可用的 good 标签/提交与当前 bad 提交。| 是否满足「找到最近可用的 good 标签/提交与当前 bad 提交。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-074） |
| 检查维度 5 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本… | 是否满足「编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-074） |

## 资源与成本口径（D05-deepen-074）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1183 token / 输出约 463 token | 按示例单价折算 USD 0.00091；种子 2263 示例：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（示例单价折算 USD 0.00091） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -48 dBm，帧长 111 B，CRC16=0xBBA7 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-074 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-deepen-074）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-074）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-074）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D05-deepen-074）。纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-deepen-074）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-deepen-074）。纠正：verify 脚本噪声大导致误判；未清理构建缓存把旧固件烧进去（记录 D05-deepen-074）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2263 示例：帧长 111 B、CRC16=0xBBA7、RSSI -48 dBm、退避 8 s、输入约 1183 token/输出约 463 token（示例单价折算 USD 0.00091） 仅作口径说明，上板需仪器与环境记录（D05-deepen-074）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-deepen-074）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-074）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-074）。

## 验收核对表（D05-deepen-074）

- [ ] 找到最近可用的 good 标签/提交与当前 bad 提交。（D05-deepen-074）
- [ ] 编写 verify.sh：构建 → 烧录（或主机模拟）→ 跑复现脚本 → 返回码。（D05-deepen-074）
- [ ] 运行 git bisect run 自动定位首个坏提交。（D05-deepen-074）
- [ ] 查看该提交 diff 与测试，修复并在同用例上回归。（D05-deepen-074）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-deepen-074）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-deepen-074）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-074）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D05-deepen-074）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-074）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-074）

## 参考与互链（D05-deepen-074）

- 基础页：[r05-074-git-bisect-eth-phy.md](r05-074-git-bisect-eth-phy.md)
- 同模块关联：[r05-deepen-078-fault-inject-eth-phy-cross-tool.md](r05-deepen-078-fault-inject-eth-phy-cross-tool.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-deepen-074）

以下来源用于「深化：以太网 PHY/RJ45 链路与 RMII：Git…」 口径核对（记录 D05-deepen-074），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-074）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-074）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-074）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-074）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-074）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII的Core Dump 与回溯分析：AI 辅助调试](./r05-deepen-073-core-dump-eth-phy-mcp-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收——团队席](./r05-deepen-075-hypothesis-loop-eth-phy-team-seat.md)
