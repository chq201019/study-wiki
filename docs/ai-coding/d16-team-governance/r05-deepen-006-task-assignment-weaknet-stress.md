---
title: "深化：调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测"
description: "弱网与并发压测：围绕「调试任务分派与上下文交付：以太网 PHY 实战」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d16-team-governance/r05-006-task-assignment.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测

「深化：调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-deepen-006）。本页按弱网与并发压测组织：验收命令为 `python3 tools/task_card_check.py task.md`，通过标准为「任务卡字段完整」，核验日期 2026-12-16；算例口径种子 6766 示例：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（示例单价折算 USD 0.000645）。

## 工程锚点表：深化：调试任务分派与上下文交付：以太网…（D16-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D16-deepen-006 |
| 主题焦点 | 弱网与并发压测：围绕「调试任务分派与上下文交付：以太网 PHY 实战」补充以太网 PHY/RJ45 链路与 RMII 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D16-deepen-006 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D16-deepen-006 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D16-deepen-006 |
| 主验证命令 | `python3 tools/task_card_check.py task.md` · 记录 D16-deepen-006 |
| 验收指标 | 任务卡字段完整 · 记录 D16-deepen-006 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D16-deepen-006 |

## 协议参数与错误码速查：深化：调试任务分派与上下文交付：以太网…（D16-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D16-deepen-006） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6766 示例：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（示例单价折算 USD 0.000645） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-deepen-006 的版本、链接与复查周期 |

## 核验事实列表（D16-deepen-006）

- **事实 1：** 任务卡含：现象、影响范围、复现步骤、已有证据、版本、截止时间与验收标准。（D16-deepen-006）
- **事实 2：** 按协议栈/硬件领域分派，指定主责人与协作人，避免多头排查重复采集。（D16-deepen-006）
- **事实 3：** 需要 AI 参与时附脱敏上下文包与权限边界，要求输出证据+下一步再执行。（D16-deepen-006）
- **事实 4：** 进展同步用固定模板（观察/假设/结论/下一步），阻塞及时升级。（D16-deepen-006）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D16-deepen-006）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D16-deepen-006）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D16-deepen-006）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D16-deepen-006）
- **事实 9：** 把故障排查任务分派给合适角色/代理并附最小上下文与验收：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D16-deepen-006）
- **事实 10：** 种子 6766 示例：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（示例单价折算 USD 0.000645）（D16-deepen-006）

## 场景拆解与适用边界：深化：调试任务分派与上下文交付：以太网…（D16-deepen-006）

面向以太网 PHY/RJ45 链路与 RMII 的「深化：调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测」（D16-deepen-006）：先列弱网与并发压测的输入/输出与判定阈值，再运行 `python3 tools/task_card_check.py task.md` 对照结果。（记录 S6766-2349/1） 团队复用时把本页的检查清单和模板放入以太网 PHY/RJ45 链路与 RMII 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S6766-2349/2）

在 D16-deepen-006 的核查（编号 S6766-2349）中，RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D16-deepen-006）。具体到 D16-deepen-006：PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D16-deepen-006）。对 D16-deepen-006 的验收而言，把故障排查任务分派给合适角色/代理并附最小上下文与验收：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D16-deepen-006）；核对通过后登记 S6766-2349。

结合弱网与并发压测，种子 6766 示例：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（示例单价折算 USD 0.000645）（D16-deepen-006）；若与预期不符，按 S6766-2349 回到原始证据定位（D16-deepen-006）。从风险控制角度，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；在 D16-deepen-006 中把它写成失败注入或回归用例（S6766-2349）。对 D16-deepen-006 的预算口径（S6766-2349）：输入 1486 token、输出 166 token、折算 USD 0.000645；伴随 0x440E/54 B/-41 dBm/2 s 的复算参数。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测」）。（记录 S6766-2349/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S6766-2349/4）

工作底稿里应保留这一条：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3（D16-deepen-006 / S6766-2349）。执行弱网与并发压测时注意：典型故障现象：link up 但 ping 不通；最终由 D16-deepen-006 的清单核验（S6766-2349）。把以下内容写入 D16-deepen-006 的复现记录：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full（S6766-2349）。本页 D16-deepen-006 的种子算例（S6766-2349）：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（USD 0.000645）。

本页 D16-deepen-006 处理「深化：调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测」，对象锁定为以太网 PHY/RJ45 链路与 RMII，方法以弱网与并发压测为主线，先固定种子 6766 示例：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（示例单价折算 USD 0.000645）。（记录 S6766-2349/5） 对 D16-deepen-006 的预算口径（S6766-2349）：输入 1486 token、输出 166 token、折算 USD 0.000645；伴随 0x440E/54 B/-41 dBm/2 s 的复算参数。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑（补充：见「深化：调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测」）。（记录 S6766-2349/6）

复核清单第 D16-deepen-006 项：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d（编号 S6766-2349）。另一条可核验信息：任务卡含：现象、影响范围、复现步骤、已有证据、版本、截止时间与验收标准。（D16-deepen-006）；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D16-deepen-006 / S6766-2349）（补充：见「深化：调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测」）。在 D16-deepen-006 的证据表中补一行：需要 AI 参与时附脱敏上下文包与权限边界，要求输出证据+下一步再执行。（D16-deepen-006）（编号 S6766-2349）。

## 交付要点（8 条）（D16-deepen-006）

1. **范围与完成定义。** 「深化：调试任务分派与上下文交付：以太网 PHY 实战——弱网与并发压测」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法弱网与并发压测，禁止把示例值当实测，任何范围外优化另立任务。记录 D16-deepen-006：对象以太网 PHY/RJ45 链路与 RMII，方法弱网与并发压测，验收命令 `python3 tools/task_card_check.py task.md`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Ethernet 文档，噪声日志先裁剪并保留行号。本页输入标识 task-assignment-weaknet-stress，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 6766 示例：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（示例单价折算 USD 0.000645）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D16-deepen-006：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D16-deepen-006：先执行 `python3 tools/task_card_check.py task.md` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D16-deepen-006）：任务卡字段完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D16-deepen-006）：任务卡缺复现步骤；次级风险多人重复抓包。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D16-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/task_card_check.py task.md` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D16-deepen-006）：下次重跑 `python3 tools/task_card_check.py task.md`，更新来源日期与遗留项清单。

## 可执行示例与模板（D16-deepen-006）

以下命令按以太网 PHY/RJ45 链路与 RMII 与弱网与并发压测的路径改写后执行，输出与版本需保存到证据目录（记录 D16-deepen-006）。

```bash
python3 tools/task_card_check.py task.md
git rev-parse HEAD && idf.py --version
python3 tools/debug_pack_check.py pack/
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 6766 示例：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（示例单价折算 USD 0.000645）
sha256sum evidence_D16-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-deepen-006）

```json
{
  "topic": "task-assignment",
  "domain": "eth-phy",
  "steps": [
    "创建任务卡并关联缺陷单。",
    "分派并同步上下文包/权限。"
  ],
  "checks": [
    "任务卡字段完整",
    "主责清晰",
    "上下文脱敏受控"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D16-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：调试任务分派与上下文交付：以太网 PHY…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：调试任务分派与上下文交付：以太网 PHY…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：调试任务分派与上下文交付：以太网 PHY…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：调试任务分派与上下文交付：以太网 PHY…」核对：任务卡字段完整 | 是否满足「任务卡字段完整」 | 命令 `python3 tools/task_card_check.py task.md` 输出… | 通过 / 需复核（D16-deepen-006） |
| 检查维度 5 | 「深化：调试任务分派与上下文交付：以太网 PHY…」核对：主责清晰 | 是否满足「主责清晰」 | 命令 `python3 tools/task_card_check.py task.md` 输出… | 通过 / 需复核（D16-deepen-006） |

## token/重试预算表（D16-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1486 token / 输出约 166 token | 按示例单价折算 USD 0.000645；种子 6766 示例：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（示例单价折算 USD 0.000645） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 54 B，CRC16=0x440E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D16-deepen-006）

- **误区 1：** 把「任务卡缺复现步骤」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-deepen-006）。纠正：多人重复抓包（记录 D16-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D16-deepen-006）。纠正：AI 越权改代码（记录 D16-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖多人重复抓包，必须保留失败输出与 diff（D16-deepen-006）。纠正：阻塞不上报（记录 D16-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6766 示例：帧长 54 B、CRC16=0x440E、RSSI -41 dBm、退避 2 s、输入约 1486 token/输出约 166 token（示例单价折算 USD 0.000645） 仅作口径说明，上板需仪器与环境记录（D16-deepen-006）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D16-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-deepen-006）。纠正：PHY 地址 strap 冲突（记录 D16-deepen-006）。

## 验收检查清单（D16-deepen-006）

- [ ] 任务卡字段完整（D16-deepen-006）
- [ ] 主责清晰（D16-deepen-006）
- [ ] 上下文脱敏受控（D16-deepen-006）
- [ ] 复盘归档（D16-deepen-006）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D16-deepen-006）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D16-deepen-006）
- [ ] 已保存 `python3 tools/task_card_check.py task.md` 的原始输出、退出码与版本/日期（2026-12-16）（D16-deepen-006）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D16-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-deepen-006）

## 关联页面（D16-deepen-006）

- 基础页：[r05-006-task-assignment.md](r05-006-task-assignment.md)
- 同模块关联：[r05-deepen-001-team-network-debug-spec-team-seat.md](r05-deepen-001-team-network-debug-spec-team-seat.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 来源与核验日期（D16-deepen-006）

以下来源用于「深化：调试任务分派与上下文交付：以太网 PHY …」 口径核对（记录 D16-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-006）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-006）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-006）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-006）

---

**上一篇**：[LoRaWAN项目AI 使用政策指南——失败案例复盘](./r05-deepen-005-ai-usage-policy-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理](./r05-deepen-007-knowledge-sharing-automation.md)
