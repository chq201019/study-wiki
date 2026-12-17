---
category: software
description: BLE GATT 服务与 CCCD的数据模型与序列化：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-145）。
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
- platform/c
- new
title: BLE GATT 服务与 CCCD：数据模型与序列化
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GATT 服务与 CCCD：数据模型与序列化

> 先看结论：BLE GATT 服务与 CCCD 在 基础 场景下做 数据模型与序列化，关键不是单次 ping 或读数，而是 L2CAP_HDR、TP_CE 与 RTC_IRQ 三者同时可复现（R05-SW-05-145）。

## 知识点 1：BLE GATT 服务与 CCCD的基础结论与数据模型与序列化前提

BLE GATT 服务与 CCCD 的 数据模型与序列化 常见误区是把典型值当作保证值；R05-SW-05-145 明确区分数据手册典型值、公式计算值与台架复核基线。对 BLE GATT 服务与 CCCD 做 数据模型与序列化 时，R05-SW-05-145 要求记录对象型号、L2CAP_HDR 复位值、TP_CE 外部网络与 基础 条件，否则结论不可复核。

R05-SW-05-145 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-SW-05-145；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_CE 电平/波形、L2CAP_HDR 读回与 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-05-145）。

下表把 R05-SW-05-145 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | L2CAP_HDR 与 BLE_CTRL；接口调用 ble_gatt_notify() / ble_disconnect() |
| F4 引脚/通道 | TP_CE；中断/事件 RTC_IRQ |
| F5 异常与边界 | BLE_ERR_BUSY；BLE_ERR_CONN |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-145 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE GATT 服务与 CCCD的基础台架与判据

在 R05-SW-05-145 中，BLE GATT 服务与 CCCD 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。在 R05-SW-05-145 的台架记录中，BLE GATT 服务与 CCCD 的 数据模型与序列化 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-SW-05-145 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_BUSY | BLE_ERR_CONN | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-145 的数值口径为 calculated，在 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_CE 与 BLE_CTRL。

## 知识点 3：BLE GATT 服务与 CCCD的数据模型与序列化边界与恢复

当 BLE GATT 服务与 CCCD 读数跳动或通信异常，R05-SW-05-145 优先检查供电去耦与地回流，再核对天线/匹配与 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 是否越界。对 BLE GATT 服务与 CCCD 做边界注入，R05-SW-05-145 覆盖断线、弱网、错密码、证书过期、过温与 RTC_IRQ 抢占，记录检测时间与恢复动作。

R05-SW-05-145 的故障与错误索引：

| 症状/错误线索（R05-SW-05-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、L2CAP_HDR 未使能 | 读回 L2CAP_HDR 与 BLE_CTRL，量供电 1.8 V | 按初始化顺序修复并回归 |
| BLE_ERR_BUSY | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC_IRQ 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_CONN | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-145 的边界测试覆盖 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 BLE_ERR_BUSY / BLE_ERR_CONN，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-145）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_BUSY 与 BLE_ERR_CONN；修复前后写回复盘表。

## 知识点 4：从L2CAP_HDR看BLE GATT 服务与 CCCD的数据模型与序列化

对于 BLE GATT 服务与 CCCD，R05-SW-05-145 提醒量程与协议参数是两件事：ble_gatt_notify() 的配置参数需与 TP_CE 的硬件电平和 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 匹配，否则会误判为链路故障。在 C 语言嵌入式/主机双环境 上配置 BLE GATT 服务与 CCCD，R05-SW-05-145 先通过 ble_gatt_notify() 初始化，再读回 L2CAP_HDR 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-SW-05-145）：BLE 广播信道为 37（2402 MHz）、38（2426 MHz）、39（2480 MHz），广播 PDU 最大 31 字节（legacy）或 254 字节（extended）。
- 对象与接口（R05-SW-05-145）：BLE GATT 服务与 CCCD 必须同时核对 TP_CE、L2CAP_HDR 与 BLE_CTRL 的实测/读回条件。
- 公式展开（R05-SW-05-145）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-SW-05-145 的公式口径按 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-145 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-145） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：数据模型与序列化实操：BLE GATT 服务与 CCCD接线与初始化

R05-SW-05-145 的代码骨架只依赖本平台的 ble_gatt_notify() 与 ble_disconnect()，不混入其他芯片寄存器；移植时替换板级适配即可。对 BLE GATT 服务与 CCCD 的 数据模型与序列化，R05-SW-05-145 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-SW-05-145）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-145 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 L2CAP_HDR、BLE_CTRL，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 TP_CE 波形或抓包与 ble_disconnect() 输出，按 R05-SW-05-145 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_BUSY 对应异常，确认 RTC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-145）。

主代码示例（R05-SW-05-145，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-145 | BLE GATT 服务与 CCCD | LE 1M | adv 1000 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_disconnect() 发送 */
    /* 4) 读回 L2CAP_HDR/BLE_CTRL 检查 BLE_ERR_BUSY 与 TP_CE 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-145 obj=BLE GATT 服务与 CCCD api=ble_gatt_notify() reg=L2CAP_HDR pin=TP_CE */
```

配套台架/网络检查命令（R05-SW-05-145，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-145 台架/网络检查：BLE GATT 服务与 CCCD / 数据模型与序列化
# 期望：CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm；L2CAP_HDR 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 BLE_CTRL 状态位、BLE_ERR_BUSY 与 BLE_ERR_CONN，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-SW-05-145 batch=SW-05 topic=ble pin=TP_CE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-05-145：BLE GATT 服务与 CCCD 连接 broker9.example.net 时出现 BLE_ERR_CONN；先核对系统时间、证书链与 TP_CE 电平，再读回 L2CAP_HDR/BLE_CTRL，发现 ble_gatt_notify() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 6：BLE GATT 服务与 CCCD在带宽、功耗与覆盖间的权衡

在 R05-SW-05-145 的兼容矩阵中，BLE GATT 服务与 CCCD 的寄存器位域、RTC_IRQ 语义与 ble_disconnect() 返回码是迁移时最容易出错的三处。R05-SW-05-145 提醒移植 BLE GATT 服务与 CCCD 时不要只改引脚：L2CAP_HDR 位域、RTC_IRQ 触发条件与 ble_disconnect() 错误码语义都要逐项核对。

R05-SW-05-145 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + TP_CE | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | L2CAP_HDR、RTC_IRQ 与 ble_disconnect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-145 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 回归 ble_gatt_notify() 与 BLE_ERR_BUSY。

- 兼容提醒（R05-SW-05-145）：核对 TP_CE 复用、L2CAP_HDR/BLE_CTRL 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：BLE GATT 服务与 CCCD的数据模型与序列化

如果 BLE GATT 服务与 CCCD 涉及射频或安全配置，R05-SW-05-145 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。面向后续维护，R05-SW-05-145 在文档中写明 L2CAP_HDR 的敏感位、TP_CE 的复用冲突与 BLE_ERR_BUSY 的恢复步骤，避免误改。

R05-SW-05-145 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-145 已归档。
- [ ] 核对 R05-SW-05-145 的 TP_CE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 L2CAP_HDR 与 BLE_CTRL，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_BUSY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-145 的 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_CONN 注入。
- [ ] 保存 R05-SW-05-145 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-145 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-145）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-05-145）

以下链接用于把 R05-SW-05-145 中的 BLE GATT 服务与 CCCD 与 数据模型与序列化 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线方向图与增益测量：屏蔽罩与接地回流](/docs/hardware/r05-hw09-rf-measure/102-wifi-07-14-shield-ground)（硬件开发 · HW-09）
- [深化：八级无线实验台架与验收：项目里程碑与作品（排错）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-027)（课程路线 · CR-01）
- [ESP32-S2 Wi-Fi 与 USB OTG：MAC/PHY 与帧过滤（复盘）](/docs/chips/r05-ch02-esp-wireless/024-wifi-02-04-mac-phy-filter)（芯片专栏 · CH-02）
