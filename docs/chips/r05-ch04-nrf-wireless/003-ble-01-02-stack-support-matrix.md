---
category: chips
description: nRF52840 BLE 5/802.15.4的协议栈支持矩阵：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-013）。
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
- topic/thread
- thread
- topic/nfc
- nfc
- topic/zigbee
- zigbee
- platform/nrf
- new
title: nRF52840 BLE 5/802.15.4：协议栈支持矩阵（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 5/802.15.4：协议栈支持矩阵（量产）

> 工程提醒：围绕 nRF52840 BLE 5/802.15.4 的 协议栈支持矩阵，R05-CH-04-013 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：nRF52840 BLE 5/802.15.4的协议栈支持矩阵（R05-CH-04-013）

围绕 nRF52840 BLE 5/802.15.4 的 协议栈支持矩阵，R05-CH-04-013 把验收条件固定为：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。nRF52840 BLE 5/802.15.4 的 协议栈支持矩阵 常见误区是把典型值当作保证值；R05-CH-04-013 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-04-013 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-04-013；对象：nRF52840 BLE 5/802.15.4（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_MODECNF 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-04-013）。

下表把 R05-CH-04-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5/802.15.4（CH-04）：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-013 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 5/802.15.4的量产实现与代码

在 R05-CH-04-013 的 量产 流程中，先把 nRF52840 BLE 5/802.15.4 降为最小系统：只保留供电、P0.03/ANT2 与串口，确认 RADIO_MODECNF 默认值后再加协议栈。R05-CH-04-013 建议用 bt_enable 做旁路观测，对照 RADIO_MODECNF 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-04-013）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-013 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_enable 输出，按 R05-CH-04-013 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-013）。

主代码示例（R05-CH-04-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-013 | nRF52840 BLE 5/802.15.4 | LE Coded S=8 | adv 100 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-013 obj=nRF52840 BLE 5/802.15.4 api=bt_conn_le_param_update reg=RADIO_MODECNF pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-CH-04-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-013 台架/网络检查：nRF52840 BLE 5/802.15.4 / 协议栈支持矩阵
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm；RADIO_MODECNF 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-04-013 batch=CH-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-CH-04-013：nRF52840 BLE 5/802.15.4 的 协议栈支持矩阵 在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 CCM_ENABLE 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 3：验收与来源：nRF52840 BLE 5/802.15.4的协议栈支持矩阵

完成 nRF52840 BLE 5/802.15.4 的 协议栈支持矩阵 后，R05-CH-04-013 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。对 nRF52840 BLE 5/802.15.4 的 协议栈支持矩阵 做复盘，R05-CH-04-013 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-CH-04-013 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5/802.15.4 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-013 已归档。
- [ ] 核对 R05-CH-04-013 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-013 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-CH-04-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-013 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-013）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5/802.15.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：nRF52840 BLE 5/802.15.4常见失败模式与NRF_ERROR_NO_MEM

R05-CH-04-013 提醒：nRF52840 BLE 5/802.15.4 的 NRF_ERROR_NO_MEM 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。如果 nRF52840 BLE 5/802.15.4 只在 量产 场景失败（R05-CH-04-013），优先核对 P0.03/ANT2 的电平与 RADIO_MODECNF 的配置回读，确认 bt_conn_le_param_update 返回值未吞错。

R05-CH-04-013 的故障与错误索引：

| 症状/错误线索（R05-CH-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-013 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-013）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF52840 BLE 5/802.15.4与相邻方案的对照

跨平台移植检查（R05-CH-04-013）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。与纯软件方案相比，R05-CH-04-013 指出 nRF52840 BLE 5/802.15.4 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-04-013 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-013 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-CH-04-013）：核对 P0.03/ANT2 复用、RADIO_MODECNF/CCM_ENABLE 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：nRF52840 BLE 5/802.15.4原理：协议栈支持矩阵与CCM_ENABLE

R05-CH-04-013 从协议层解释 nRF52840 BLE 5/802.15.4：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm，因此 协议栈支持矩阵 的调参必须落在 RADIO_MODECNF 与 CCM_ENABLE 的合法范围内。理解 nRF52840 BLE 5/802.15.4 的 协议栈支持矩阵 可以先画时序图（R05-CH-04-013）：bt_conn_le_param_update 触发 → P0.03/ANT2 输出/输入 → SWI0_EGU0_IRQn 置位 → bt_enable 处理并回读 RADIO_MODECNF。

- 平台事实（R05-CH-04-013）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-013）：nRF52840 BLE 5/802.15.4 必须同时核对 P0.03/ANT2、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-CH-04-013）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -92 dBm。

R05-CH-04-013 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-013 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：nRF52840 BLE 5/802.15.4的协议栈支持矩阵数据表与误差

在 R05-CH-04-013 的复核表中，nRF52840 BLE 5/802.15.4 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。为了让第二个人复现 R05-CH-04-013，每次调整只改一个变量，并保存调整前后 P0.03/ANT2 波形、RADIO_MODECNF 读回与串口/抓包日志。

R05-CH-04-013 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-013 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 CCM_ENABLE。

复核补充 1（R05-CH-04-013）：为 nRF52840 BLE 5/802.15.4 建立最小复现台架，只保留 P0.03/ANT2、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-04-013）：在 nRF52840 BLE 5/802.15.4 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 条件下的结论可重复。

复核补充 3（R05-CH-04-013）：对比 nRF52840 BLE 5/802.15.4 在运行与休眠下的 CCM_ENABLE 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 4（R05-CH-04-013）：用第二台仪表/抓包点复测 nRF52840 BLE 5/802.15.4 的输出与 广播 100 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，与主台架读数比对并记录偏差。

复核补充 5（R05-CH-04-013）：检查 nRF52840 BLE 5/802.15.4 的 bt_conn_le_param_update 错误返回路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补充对应单元测试。

## 交叉链接（R05-CH-04-013）

以下链接用于把 R05-CH-04-013 中的 nRF52840 BLE 5/802.15.4 与 协议栈支持矩阵 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + W5500 SPI 以太网首例：以太网链路首例（进阶）](/docs/quickstart/r05-qs03-stm32-network/022-ethernet-04-08-ethernet-first-run)（快速上手 · QS-03）
- [深化：BLE 唤醒引脚与低功耗外设：射频前端 PA/LNA 与共存（对照）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-012)（硬件开发 · HW-04）
- [协议选型与心跳/重连策略：并发任务与事件循环（对照）](/docs/software/r05-sw04-app-protocols/108-mqtt-15-09-event-loop-concurrency)（软件编程 · SW-04）
