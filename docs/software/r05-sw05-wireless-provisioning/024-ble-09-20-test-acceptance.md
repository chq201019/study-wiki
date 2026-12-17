---
category: software
description: Zigbee 3.0 入网与 ZCL的测试台架与验收清单：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-067）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/network
- network
- topic/zigbee
- zigbee
- platform/c
- new
title: Zigbee 3.0 入网与 ZCL：测试台架与验收清单（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Zigbee 3.0 入网与 ZCL：测试台架与验收清单（量产）

> 主题记录 R05-SW-05-067：SW-05 的 Zigbee 3.0 入网与 ZCL 在 测试台架与验收清单 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：Zigbee 3.0 入网与 ZCL与测试台架与验收清单

R05-SW-05-067 明确 Zigbee 3.0 入网与 ZCL 的 测试台架与验收清单 适用边界：Coordinator/Router/End Device，PAN ID/Channel 11–26，Trust Center Link Key，ZCL 帧含帧控制/序列号/命令 ID，On/Off Cluster 0x0006；超出该边界时结论只作参考，必须按新条件复测。对 Zigbee 3.0 入网与 ZCL 做 测试台架与验收清单 时，R05-SW-05-067 要求记录对象型号、BLE_GAP_CFG 复位值、TP_CE 外部网络与 量产 条件，否则结论不可复核。

R05-SW-05-067 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-SW-05-067；对象：Zigbee 3.0 入网与 ZCL（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Coordinator/Router/End Device，PAN ID/Channel 11–26，Trust Center Link Key，ZCL 帧含帧控制/序列号/命令 ID，On/Off Cluster 0x0006。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、BLE_GAP_CFG 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-05-067）。

下表把 R05-SW-05-067 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zigbee 3.0 入网与 ZCL（SW-05）：Coordinator/Router/End Device，PAN ID/Channel 11–26，Trust Center Link Key，ZCL 帧含帧控制/序列号/命令 ID，On/Off Cluster 0x0006 |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BLE_GAP_CFG 与 BLE_CTRL；接口调用 ble_init() / ble_disconnect() |
| F4 引脚/通道 | TP_CE；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_MTU；BLE_ERR_BUSY |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-067 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：Zigbee 3.0 入网与 ZCL的测试台架与验收清单

R05-SW-05-067 对 Zigbee 3.0 入网与 ZCL 做拉偏：供电 ±10%、距离/负载按 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-SW-05-067 要求 Zigbee 3.0 入网与 ZCL 的测试报告列出失败样本与复现步骤，特别是 BLE_ERR_MTU 出现时的 TP_CE 波形与 BLE_CTRL 状态。

R05-SW-05-067 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_MTU | BLE_ERR_BUSY | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-067 的数值口径为 calculated，在 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 BLE_CTRL。

## 知识点 3：从RTC_IRQ查Zigbee 3.0 入网与 ZCL的测试台架与验收清单异常

R05-SW-05-067 处理 Zigbee 3.0 入网与 ZCL 的 测试台架与验收清单 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。R05-SW-05-067 提醒：Zigbee 3.0 入网与 ZCL 的 BLE_ERR_BUSY 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-05-067 的故障与错误索引：

| 症状/错误线索（R05-SW-05-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、BLE_GAP_CFG 未使能 | 读回 BLE_GAP_CFG 与 BLE_CTRL，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_MTU | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-067 的边界测试覆盖 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 BLE_ERR_MTU / BLE_ERR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-067）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_MTU 与 BLE_ERR_BUSY；修复前后写回复盘表。

## 知识点 4：公式与事实：Zigbee 3.0 入网与 ZCL的测试台架与验收清单

BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）；因此在 R05-SW-05-067 中检查 Zigbee 3.0 入网与 ZCL 时，TP_CE 的外部条件与 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 必须一起核对。R05-SW-05-067 从协议层解释 Zigbee 3.0 入网与 ZCL：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended），因此 测试台架与验收清单 的调参必须落在 BLE_GAP_CFG 与 BLE_CTRL 的合法范围内。

- 平台事实（R05-SW-05-067）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-067）：Zigbee 3.0 入网与 ZCL 必须同时核对 TP_CE、BLE_GAP_CFG 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-067）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-SW-05-067 的公式口径按 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-067 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-067） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：可复现步骤：Zigbee 3.0 入网与 ZCL的测试台架与验收清单

接线前在 R05-SW-05-067 中用万用表确认 3.3 V 电源极性、共地与 TP_CE 无短路，再上电执行 ble_init() 初始化。对 Zigbee 3.0 入网与 ZCL 的 测试台架与验收清单，R05-SW-05-067 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-SW-05-067）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-067 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_GAP_CFG、BLE_CTRL，调用 ble_init() 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_disconnect() 输出，按 R05-SW-05-067 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_MTU 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-067）。

主代码示例（R05-SW-05-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-067 | Zigbee 3.0 入网与 ZCL | LE 1M | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_init()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 BLE_GAP_CFG/BLE_CTRL 检查 BLE_ERR_MTU 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-067 obj=Zigbee 3.0 入网与 ZCL api=ble_init() reg=BLE_GAP_CFG pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-05-067，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-067 台架/网络检查：Zigbee 3.0 入网与 ZCL / 测试台架与验收清单
# 期望：CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm；BLE_GAP_CFG 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、BLE_ERR_MTU 与 BLE_ERR_BUSY，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-SW-05-067 batch=SW-05 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-067：量产 验证中 Zigbee 3.0 入网与 ZCL 触发“BLE_ERR_MTU”；现场先量 3.3 V 供电与 TP_CE 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 RTC_IRQ 与抓包，读回 BLE_GAP_CFG 发现配置位未生效；根因是初始化顺序与 ble_init() 调用时机冲突，修正后恢复 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm，余量 62.8 dB。

## 知识点 6：Zigbee 3.0 入网与 ZCL在带宽、功耗与覆盖间的权衡

若替代 Zigbee 3.0 入网与 ZCL，R05-SW-05-067 要求用相同 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 用例回归，并比较 BLE_ERR_MTU 的处理差异与日志可观测性。从物料与维护角度，R05-SW-05-067 建议把 Zigbee 3.0 入网与 ZCL 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-05-067 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_init() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_GAP_CFG、RTC_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-067 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 回归 ble_init() 与 BLE_ERR_MTU。

- 兼容提醒（R05-SW-05-067）：核对 TP_CE 复用、BLE_GAP_CFG/BLE_CTRL 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：测试台架与验收清单最终检查：Zigbee 3.0 入网与 ZCL

验收记录（R05-SW-05-067）需包含失败用例与恢复时间：Zigbee 3.0 入网与 ZCL 的 测试台架与验收清单 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。交接 Zigbee 3.0 入网与 ZCL 的 测试台架与验收清单（R05-SW-05-067）需写明 BLE_GAP_CFG/BLE_CTRL 的易错位、TP_CE 复用限制与重连/回滚步骤。

R05-SW-05-067 交付前逐项勾选：
- [ ] 确认 Zigbee 3.0 入网与 ZCL 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-067 已归档。
- [ ] 核对 R05-SW-05-067 的 TP_CE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_GAP_CFG 与 BLE_CTRL，确认 ble_init() 调用成功且无 BLE_ERR_MTU。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-067 的 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_BUSY 注入。
- [ ] 保存 R05-SW-05-067 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-067 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-067）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 Zigbee 3.0 入网与 ZCL 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-067）

以下链接用于把 R05-SW-05-067 中的 Zigbee 3.0 入网与 ZCL 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Thread 边界路由器硬件：模组选型与替代对照（认证）](/docs/hardware/r05-hw04-ble-802154-hardware/019-ble-11-18-module-selection)（硬件开发 · HW-04）
- [BLE 阶段：常见卡点与突破（复盘）](/docs/course/r05-cr04-embedded-network-route/057-ble-03-15-stuck-points)（课程路线 · CR-04）
- [ESP32-C6 Wi-Fi 6 + 802.15.4：协议栈支持矩阵（低功耗）](/docs/chips/r05-ch02-esp-wireless/012-wifi-05-02-stack-support-matrix)（芯片专栏 · CH-02）
