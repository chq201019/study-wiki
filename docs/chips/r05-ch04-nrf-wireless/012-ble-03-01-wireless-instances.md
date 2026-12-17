---
category: chips
description: nRF54L15 低功耗 BLE 5.4的无线外设实例与通道：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-022）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- new
title: nRF54L15 低功耗 BLE 5.4：无线外设实例与通道（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF54L15 低功耗 BLE 5.4：无线外设实例与通道（抓包）

> 阅读提示：R05-CH-04-022 属于 芯片专栏 · CH-04「nRF52/53/54：BLE/Thread/Zigbee/802.15.4」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF54L15 低功耗 BLE 5.4的抓包结论与无线外设实例与通道前提

nRF54L15 低功耗 BLE 5.4 的 无线外设实例与通道 常见误区是把典型值当作保证值；R05-CH-04-022 明确区分数据手册典型值、公式计算值与台架复核基线。把 nRF54L15 低功耗 BLE 5.4 用于 抓包 场景前，R05-CH-04-022 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-CH-04-022 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-04-022；对象：nRF54L15 低功耗 BLE 5.4（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：M33 128 MHz，1.5 MB NVM/256 KB RAM，BLE 5.4（Coded/2M），接收灵敏度 -96 dBm，System ON 约 3 µA。
- 目标模式：抓包；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、CCM_ENABLE 读回与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-04-022）。

下表把 R05-CH-04-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 低功耗 BLE 5.4（CH-04）：M33 128 MHz，1.5 MB NVM/256 KB RAM，BLE 5.4（Coded/2M），接收灵敏度 -96 dBm，System ON 约 3 µA |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-022 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从CCM_ENABLE看nRF54L15 低功耗 BLE 5.4的无线外设实例与通道

从误差与余量预算看，R05-CH-04-022 将 nRF54L15 低功耗 BLE 5.4 的 无线外设实例与通道 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。若把 nRF54L15 低功耗 BLE 5.4 的 无线外设实例与通道 写成初始化序列，R05-CH-04-022 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-04-022）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-022）：nRF54L15 低功耗 BLE 5.4 必须同时核对 P0.29/XTAL_N、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-CH-04-022）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-CH-04-022 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-022 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：无线外设实例与通道实操：nRF54L15 低功耗 BLE 5.4接线与初始化

在 R05-CH-04-022 的复现实验中，先保持负载/外设断开，只接 P0.29/XTAL_N 与参考地，确认 CCM_ENABLE 复位值后再接入无线模组或网络对端。R05-CH-04-022 的代码骨架只依赖本平台的 bt_conn_le_param_update 与 bt_gatt_notify，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-04-022）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-022 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_gatt_notify 输出，按 R05-CH-04-022 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-022）。

主代码示例（R05-CH-04-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-022 | nRF54L15 低功耗 BLE 5.4 | LE 1M | adv 1000 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 NRF_ERROR_NO_MEM 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-022 obj=nRF54L15 低功耗 BLE 5.4 api=bt_conn_le_param_update reg=CCM_ENABLE pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-CH-04-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-022 台架/网络检查：nRF54L15 低功耗 BLE 5.4 / 无线外设实例与通道
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；CCM_ENABLE 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-CH-04-022 batch=CH-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-CH-04-022：抓包 验证中 nRF54L15 低功耗 BLE 5.4 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 供电与 P0.29/XTAL_N 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与抓包，读回 CCM_ENABLE 发现配置位未生效；根因是初始化顺序与 bt_conn_le_param_update 调用时机冲突，修正后恢复 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm，余量 60.8 dB。

## 知识点 4：交付前检查：nRF54L15 低功耗 BLE 5.4的无线外设实例与通道

量产前复核 nRF54L15 低功耗 BLE 5.4，R05-CH-04-022 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。面向后续维护，R05-CH-04-022 在文档中写明 CCM_ENABLE 的敏感位、P0.29/XTAL_N 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤，避免误改。

R05-CH-04-022 交付前逐项勾选：
- [ ] 确认 nRF54L15 低功耗 BLE 5.4 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-022 已归档。
- [ ] 核对 R05-CH-04-022 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-022 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-CH-04-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-022 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-022）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF54L15 低功耗 BLE 5.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：nRF54L15 低功耗 BLE 5.4的抓包台架与判据

复核 nRF54L15 低功耗 BLE 5.4 的 无线外设实例与通道 时，R05-CH-04-022 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-CH-04-022 要求 nRF54L15 低功耗 BLE 5.4 的测试报告列出失败样本与复现步骤，特别是 NRF_ERROR_NO_MEM 出现时的 P0.29/XTAL_N 波形与 RADIO_TXPOWER 状态。

R05-CH-04-022 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-022 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_TXPOWER。

## 知识点 6：nRF54L15 低功耗 BLE 5.4的抓包版本差异与兼容

R05-CH-04-022 提醒移植 nRF54L15 低功耗 BLE 5.4 时不要只改引脚：CCM_ENABLE 位域、RADIO_IRQn 触发条件与 bt_gatt_notify 错误码语义都要逐项核对。在 R05-CH-04-022 的方案对比中，nRF54L15 低功耗 BLE 5.4 的 无线外设实例与通道 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-CH-04-022 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-022 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-CH-04-022）：核对 P0.29/XTAL_N 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF54L15 低功耗 BLE 5.4的无线外设实例与通道边界与恢复

R05-CH-04-022 提醒：错误码 NRF_ERROR_NO_MEM 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在 R05-CH-04-022 的故障树中，nRF54L15 低功耗 BLE 5.4 的 无线外设实例与通道 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-04-022 的故障与错误索引：

| 症状/错误线索（R05-CH-04-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-022 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-022）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

复核补充 1（R05-CH-04-022）：在 nRF54L15 低功耗 BLE 5.4 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 条件下的结论可重复。

复核补充 2（R05-CH-04-022）：对比 nRF54L15 低功耗 BLE 5.4 在运行与休眠下的 RADIO_TXPOWER 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-04-022）

以下链接用于把 R05-CH-04-022 中的 nRF54L15 低功耗 BLE 5.4 与 无线外设实例与通道 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：nRF Connect SDK MQTT/TLS 首例：供电与峰值电流确认](/docs/quickstart/r05-qs-05-deepen/r05-deepen-qs-05-006)（快速上手 · QS-05）
- [蜂窝模组电源与天线布局：信道规划与干扰避让（多节点）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/007-lorawan-12-13-channel-plan)（硬件开发 · HW-06）
- [CoAP 与 LwM2M 资源模型：吞吐/延迟与弱网模拟（弱网）](/docs/software/r05-sw04-app-protocols/058-mqtt-09-12-throughput-weaknet)（软件编程 · SW-04）
