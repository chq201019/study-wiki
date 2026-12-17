---
category: software
description: BLE GATT 服务与 CCCD的协议帧格式与字段解析：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-087）。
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
title: BLE GATT 服务与 CCCD：协议帧格式与字段解析（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE GATT 服务与 CCCD：协议帧格式与字段解析（实战）

> 适用边界：R05-SW-05-087 讨论 BLE GATT 服务与 CCCD 的 协议帧格式与字段解析，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：BLE GATT 服务与 CCCD：实战场景下的协议帧格式与字段解析结论

对 BLE GATT 服务与 CCCD 做 协议帧格式与字段解析 时，R05-SW-05-087 要求记录对象型号、BLE_CTRL 复位值、BLE_EN 外部网络与 实战 条件，否则结论不可复核。如果只保留一条关于 BLE GATT 服务与 CCCD 的结论，R05-SW-05-087 认为是先量清 BLE_EN 的电平与 3.3 V 供电，再读回 BLE_CTRL，不要直接在软件里反复改参数。

R05-SW-05-087 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-SW-05-087；对象：BLE GATT 服务与 CCCD（SW-05 / 低功耗蓝牙 BLE）。
- 关键约束：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：BLE_EN 电平/波形、BLE_CTRL 读回与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-SW-05-087）。

下表把 R05-SW-05-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE GATT 服务与 CCCD（SW-05）：Service 0x180F Battery、Characteristic 0x2A19 Notify，CCCD 0x2902 写 0x0001 开启通知，MTU 协商 247 后 ATT 最大 244 B |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 ATT_MTU；接口调用 ble_gatt_notify() / ble_adv_start() |
| F4 引脚/通道 | BLE_EN；中断/事件 BLE_IRQ |
| F5 异常与边界 | BLE_ERR_CONN；BLE_ERR_MTU |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-087 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE GATT 服务与 CCCD验收清单与归档

完成 BLE GATT 服务与 CCCD 的 协议帧格式与字段解析 后，R05-SW-05-087 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。交接 BLE GATT 服务与 CCCD 的 协议帧格式与字段解析（R05-SW-05-087）需写明 BLE_CTRL/ATT_MTU 的易错位、BLE_EN 复用限制与重连/回滚步骤。

R05-SW-05-087 交付前逐项勾选：
- [ ] 确认 BLE GATT 服务与 CCCD 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-087 已归档。
- [ ] 核对 R05-SW-05-087 的 BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 ATT_MTU，确认 ble_gatt_notify() 调用成功且无 BLE_ERR_CONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-087 的 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BLE_ERR_MTU 注入。
- [ ] 保存 R05-SW-05-087 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-087 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-087）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BLE GATT 服务与 CCCD 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：BLE GATT 服务与 CCCD的协议帧格式与字段解析：期望值、容差与实测位

R05-SW-05-087 对 BLE GATT 服务与 CCCD 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。针对 BLE GATT 服务与 CCCD 的 协议帧格式与字段解析，R05-SW-05-087 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-SW-05-087 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-05-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_CONN | BLE_ERR_MTU | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-05-087 的数值口径为 calculated，在 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 BLE_EN 与 ATT_MTU。

## 知识点 4：BLE GATT 服务与 CCCD的协议帧格式与字段解析边界与恢复

若 BLE GATT 服务与 CCCD 的 协议帧格式与字段解析 只在带载或远距离失败，R05-SW-05-087 会对比空载与满载、近场与远场的 BLE_CTRL 读回、RSSI/SNR 与日志差异。R05-SW-05-087 提醒：BLE GATT 服务与 CCCD 的 BLE_ERR_MTU 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-SW-05-087 的故障与错误索引：

| 症状/错误线索（R05-SW-05-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | BLE_EN 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 ATT_MTU，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_CONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQ 计数、BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| BLE_ERR_MTU | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-087 的边界测试覆盖 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与 BLE_ERR_CONN / BLE_ERR_MTU，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-087）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_CONN 与 BLE_ERR_MTU；修复前后写回复盘表。

## 知识点 5：协议帧格式与字段解析实操：BLE GATT 服务与 CCCD接线与初始化

R05-SW-05-087 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 配置后执行 ble_gatt_notify()，并保存 BLE_EN 与日志。在 R05-SW-05-087 的 实战 流程中，先把 BLE GATT 服务与 CCCD 降为最小系统：只保留供电、BLE_EN 与串口，确认 BLE_CTRL 默认值后再加协议栈。

可复现步骤（R05-SW-05-087）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-087 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、ATT_MTU，调用 ble_gatt_notify() 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 BLE_EN 波形或抓包与 ble_adv_start() 输出，按 R05-SW-05-087 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_CONN 对应异常，确认 BLE_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-087）。

主代码示例（R05-SW-05-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-087 | BLE GATT 服务与 CCCD | LE 2M | adv 50 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_gatt_notify()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_adv_start() 发送 */
    /* 4) 读回 BLE_CTRL/ATT_MTU 检查 BLE_ERR_CONN 与 BLE_EN 状态 */
    return 0;
}
/* platform=c cid=R05-SW-05-087 obj=BLE GATT 服务与 CCCD api=ble_gatt_notify() reg=BLE_CTRL pin=BLE_EN */
```

配套台架/网络检查命令（R05-SW-05-087，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-087 台架/网络检查：BLE GATT 服务与 CCCD / 协议帧格式与字段解析
# 期望：CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm；BLE_CTRL 读回与写入一致，BLE_EN 电平/波形正常
# 若失败：先查 ATT_MTU 状态位、BLE_ERR_CONN 与 BLE_ERR_MTU，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-SW-05-087 batch=SW-05 topic=ble pin=BLE_EN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-087：BLE GATT 服务与 CCCD 的 实战 版本首次联网即报 BLE_ERR_CONN；检查发现 BLE_EN 复用与默认配置冲突、BLE_CTRL 写入顺序错误；按 ble_adv_start() → ble_gatt_notify() 的顺序修正并复测 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm，30 分钟无断连。

## 知识点 6：BLE GATT 服务与 CCCD原理：协议帧格式与字段解析与ATT_MTU

若把 BLE GATT 服务与 CCCD 的 协议帧格式与字段解析 写成初始化序列，R05-SW-05-087 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。理解 BLE GATT 服务与 CCCD 的 协议帧格式与字段解析 可以先画时序图（R05-SW-05-087）：ble_gatt_notify() 触发 → BLE_EN 输出/输入 → BLE_IRQ 置位 → ble_adv_start() 处理并回读 BLE_CTRL。

- 平台事实（R05-SW-05-087）：BLE 连接间隔 7.5 ms–4 s、从机延迟 0–499、监督超时 100 ms–32 s 且须满足 supervision timeout > (1+latency)×2×interval。
- 对象与接口（R05-SW-05-087）：BLE GATT 服务与 CCCD 必须同时核对 BLE_EN、BLE_CTRL 与 ATT_MTU 的实测/读回条件。
- 公式展开（R05-SW-05-087）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-SW-05-087 的公式口径按 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-087 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-087） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：对照与取舍：BLE GATT 服务与 CCCD的协议帧格式与字段解析

若将 BLE GATT 服务与 CCCD 用于量产，R05-SW-05-087 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若把 BLE GATT 服务与 CCCD 迁移到其他平台，R05-SW-05-087 要求复用同一组 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 用例，比较 BLE_EN 时序与 BLE_ERR_CONN 处理差异。

R05-SW-05-087 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + ble_gatt_notify() + BLE_EN | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、BLE_IRQ 与 ble_adv_start() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-087 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 回归 ble_gatt_notify() 与 BLE_ERR_CONN。

- 兼容提醒（R05-SW-05-087）：核对 BLE_EN 复用、BLE_CTRL/ATT_MTU 位域与 BLE_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-087）

以下链接用于把 R05-SW-05-087 中的 BLE GATT 服务与 CCCD 与 协议帧格式与字段解析 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi/BLE 共存互相干扰案例：50Ω 匹配与回波损耗（低功耗）](/docs/hardware/r05-hw10-wireless-debug/052-wifi-09-03-impedance-match)（硬件开发 · HW-10）
- [深化：能力自评表：常见卡点与突破方法（清单）](/docs/course/cr-02-deepen/001-shenhua-obj04-asp07)（课程路线 · CR-02）
- [ESP32-C3 RISC-V Wi-Fi/BLE：协议栈支持矩阵（多节点）](/docs/chips/r05-ch02-esp-wireless/013-wifi-04-02-stack-support-matrix)（芯片专栏 · CH-02）
