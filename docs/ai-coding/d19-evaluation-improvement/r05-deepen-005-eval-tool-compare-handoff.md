---
title: "深化：以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「以太网 PHY项目工具/模型横向对比指南」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r05-005-eval-tool-compare.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀

「深化：以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-005）。本页按团队交接与知识沉淀组织：验收命令为 `python3 tools/compare_eval.py --runs runs/toolA runs/toolB`，通过标准为「任务/预算/版本一致」，核验日期 2026-12-16；算例口径种子 9696 示例：帧长 104 B、CRC16=0x0FE0、RSSI -56 dBm、退避 2 s、输入约 1616 token/输出约 216 token（示例单价折算 USD 0.000744）。

## 对象、参数与验收锚点：深化：以太网 PHY项目工具…（D19-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D19-deepen-005 |
| 主题焦点 | 团队交接与知识沉淀：围绕「以太网 PHY项目工具/模型横向对比指南」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-005 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D19-deepen-005 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D19-deepen-005 |
| 主验证命令 | `python3 tools/compare_eval.py --runs runs/toolA runs/toolB` · 记录 D19-deepen-005 |
| 验收指标 | 任务/预算/版本一致 · 记录 D19-deepen-005 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D19-deepen-005 |

## 参数、时序与日志速查：深化：以太网 PHY项目工具…（D19-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D19-deepen-005） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9696 示例：帧长 104 B、CRC16=0x0FE0、RSSI -56 dBm、退避 2 s、输入约 1616 token/输出约 216 token（示例单价折算 USD 0.000744） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-005 的版本、链接与复查周期 |

## 可核验事实（10 条）（D19-deepen-005）

- **事实 1：** 固定任务集、环境、权限与最大轮次/预算，记录版本/日期 2026-12-16。（D19-deepen-005）
- **事实 2：** 对比指标：成功率、根因准确率、耗时、token/费用、越权/危险操作次数、人工接管率。（D19-deepen-005）
- **事实 3：** 盲评/自动脚本+人工评审结合，避免品牌偏好。（D19-deepen-005）
- **事实 4：** 结论区分任务类型，不做单一总分排名。（D19-deepen-005）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D19-deepen-005）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D19-deepen-005）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D19-deepen-005）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D19-deepen-005）
- **事实 9：** 对多个 AI 工具/模型在相同网络任务上做公平对比：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D19-deepen-005）
- **事实 10：** 种子 9696 示例：帧长 104 B、CRC16=0x0FE0、RSSI -56 dBm、退避 2 s、输入约 1616 token/输出约 216 token（示例单价折算 USD 0.000744）（D19-deepen-005）

## 场景拆解与工程边界：深化：以太网 PHY项目工具…（D19-deepen-005）

对「深化：以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀」而言（D19-deepen-005），最省时间的顺序是先核对 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按团队交接与知识沉淀执行并保留 `python3 tools/compare_eval.py --runs runs/toolA runs/toolB` 的原始输出。（记录 S9696-0045/1） 每条结论都对应 ESP-IDF Ethernet 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D19-deepen-005）。（记录 S9696-0045/2）

本页证据要求写明：典型故障现象：高速丢包/CRC 错误增长，并据此记录 S9696-0045。复核 D19-deepen-005 时逐字确认：日志样例：E (3400) eth: phy read timeout addr=0（S9696-0045）。复核清单第 D19-deepen-005 项：成功/成本/安全指标齐全（编号 S9696-0045）。

在以太网 PHY/RJ45 链路与 RMII 任务里，统计分析并做显著性/失败案例对比，随后用 D19-deepen-005/S9696-0045 的记录对照预期。执行团队交接与知识沉淀时注意：对比指标：成功率、根因准确率、耗时、token/费用、越权/危险操作次数、人工接管率。（D19-deepen-005）；最终由 D19-deepen-005 的清单核验（S9696-0045）。示例值核对行（D19-deepen-005 / S9696-0045）：104 B、CRC16=0x0FE0、-56 dBm、退避 2 s、token 1616/216、费用 USD 0.000744。

操作时先读 ESP-IDF Ethernet 文档的版本与章节，再对照本地 `python3 tools/compare_eval.py --runs runs/toolA runs/toolB` 输出；若结果不符，回到 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 检查配置差异（补充：见「深化：以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀」）。（记录 S9696-0045/3） 本页 D19-deepen-005 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S9696-0045/4）

在 D19-deepen-005 的核查（编号 S9696-0045）中，结论区分任务类型，不做单一总分排名。（D19-deepen-005）。另一条可核验信息：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D19-deepen-005）；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D19-deepen-005 / S9696-0045）（补充：见「深化：以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀」）。复核清单第 D19-deepen-005 项：以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D19-deepen-005）（编号 S9696-0045）。对 D19-deepen-005 的预算口径（S9696-0045）：输入 1616 token、输出 216 token、折算 USD 0.000744；伴随 0x0FE0/104 B/-56 dBm/2 s 的复算参数。

把「深化：以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀」当作一次可复跑的小工程（D19-deepen-005）：对象以太网 PHY/RJ45 链路与 RMII，关键约束 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，并用团队交接与知识沉淀固定变量。（记录 S9696-0045/5） 示例值核对行（D19-deepen-005 / S9696-0045）：104 B、CRC16=0x0FE0、-56 dBm、退避 2 s、token 1616/216、费用 USD 0.000744。本页算例/预算口径：种子 9696 示例：帧长 104 B、CRC16=0x0FE0、RSSI -56 dBm、退避 2 s、输入约 1616 token/输出约 216 token（示例单价折算 USD 0.000744）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S9696-0045/6）

在 D19-deepen-005 的证据表中补一行：种子 9696 示例：帧长 104 B、CRC16=0x0FE0、RSSI -56 dBm、退避 2 s、输入约 1616 token/输出约 216 token（示例单价折算 USD 0.000744）（D19-deepen-005）（编号 S9696-0045）。结合团队交接与知识沉淀，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；若与预期不符，按 S9696-0045 回到原始证据定位（D19-deepen-005）。记录 D19-deepen-005 的关键前提：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；对应 S9696-0045 的证据文件。

## 关键要点（8 条）（D19-deepen-005）

1. **范围与完成定义。** 处理「深化：以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀」时先固定完成定义：以 `python3 tools/compare_eval.py --runs runs/toolA runs/toolB` 复跑并满足「任务/预算/版本一致」，改动范围限定在以太网 PHY/RJ45 链路与 RMII，不顺手修改无关模块。记录 D19-deepen-005：对象以太网 PHY/RJ45 链路与 RMII，方法团队交接与知识沉淀，验收命令 `python3 tools/compare_eval.py --runs runs/toolA runs/toolB`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Ethernet 文档，噪声日志先裁剪并保留行号。本页输入标识 eval-tool-compare-handoff，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 9696 示例：帧长 104 B、CRC16=0x0FE0、RSSI -56 dBm、退避 2 s、输入约 1616 token/输出约 216 token（示例单价折算 USD 0.000744）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D19-deepen-005：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/compare_eval.py --runs runs/toolA runs/toolB` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D19-deepen-005：先执行 `python3 tools/compare_eval.py --runs runs/toolA runs/toolB` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D19-deepen-005）：任务/预算/版本一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D19-deepen-005）：不同任务集/预算不可比；次级风险忽略危险操作/越权。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D19-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D19-deepen-005）：下次重跑 `python3 tools/compare_eval.py --runs runs/toolA runs/toolB`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D19-deepen-005）

以下命令按以太网 PHY/RJ45 链路与 RMII 与团队交接与知识沉淀的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-005）（补充：见「深化：以太网 PHY项目工具/模型横向对比指南——团队交接与知识沉淀」）。

```bash
python3 tools/compare_eval.py --runs runs/toolA runs/toolB
python3 tools/stats_summary.py runs/*/metrics.json
grep -n 'version\|date' runs/*/meta.json
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 9696 示例：帧长 104 B、CRC16=0x0FE0、RSSI -56 dBm、退避 2 s、输入约 1616 token/输出约 216 token（示例单价折算 USD 0.000744）
sha256sum evidence_D19-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-005）

```json
{
  "topic": "eval-tool-compare",
  "domain": "eth-phy",
  "steps": [
    "冻结任务集与环境镜像。",
    "逐工具运行并采集日志。"
  ],
  "checks": [
    "任务/预算/版本一致",
    "成功/成本/安全指标齐全",
    "失败案例解释"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D19-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：以太网 PHY项目工具/模型横向对比指南——团…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：以太网 PHY项目工具/模型横向对比指南——团…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：以太网 PHY项目工具/模型横向对比指南——团…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：以太网 PHY项目工具/模型横向对比指南——团…」核对：任务/预算/版本一致 | 是否满足「任务/预算/版本一致」 | 命令 `python3 tools/compare_eval.py --runs runs… | 通过 / 需复核（D19-deepen-005） |
| 检查维度 5 | 「深化：以太网 PHY项目工具/模型横向对比指南——团…」核对：成功/成本/安全指标齐全 | 是否满足「成功/成本/安全指标齐全」 | 命令 `python3 tools/compare_eval.py --runs runs… | 通过 / 需复核（D19-deepen-005） |

## 时间窗口与预算（D19-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1616 token / 输出约 216 token | 按示例单价折算 USD 0.000744；种子 9696 示例：帧长 104 B、CRC16=0x0FE0、RSSI -56 dBm、退避 2 s、输入约 1616 token/输出约 216 token（示例单价折算 USD 0.000744） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -56 dBm，帧长 104 B，CRC16=0x0FE0 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D19-deepen-005）

- **误区 1：** 把「不同任务集/预算不可比」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-005）。纠正：忽略危险操作/越权（记录 D19-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D19-deepen-005）。纠正：只看平均分不看方差（记录 D19-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略危险操作/越权，必须保留失败输出与 diff（D19-deepen-005）。纠正：结论外推过度（记录 D19-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9696 示例：帧长 104 B、CRC16=0x0FE0、RSSI -56 dBm、退避 2 s、输入约 1616 token/输出约 216 token（示例单价折算 USD 0.000744） 仅作口径说明，上板需仪器与环境记录（D19-deepen-005）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D19-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-005）。纠正：PHY 地址 strap 冲突（记录 D19-deepen-005）。

## 交付前自查（D19-deepen-005）

- [ ] 任务/预算/版本一致（D19-deepen-005）
- [ ] 成功/成本/安全指标齐全（D19-deepen-005）
- [ ] 失败案例解释（D19-deepen-005）
- [ ] 结论按场景区分（D19-deepen-005）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D19-deepen-005）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D19-deepen-005）
- [ ] 已保存 `python3 tools/compare_eval.py --runs runs/toolA runs/toolB` 的原始输出、退出码与版本/日期（2026-12-16）（D19-deepen-005）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D19-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-005）

## 关联页面（D19-deepen-005）

- 基础页：[r05-005-eval-tool-compare.md](r05-005-eval-tool-compare.md)
- 同模块关联：[r05-deepen-007-eval-quality-metrics-capture-perm.md](r05-deepen-007-eval-quality-metrics-capture-perm.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与访问日期（D19-deepen-005）

以下来源用于「深化：以太网 PHY项目工具/模型横向对比指南——团队交接与知识…」 口径核对（记录 D19-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）

---

**上一篇**：[专题：修复成功率评测（LoRaWAN）——自动化脚本与批处理](./r05-deepen-004-eval-fix-success-automation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测回归门禁：RTOS 网络崩溃实战——网络出口、代理与离线回退](./r05-deepen-006-eval-regression-egress-offline.md)
