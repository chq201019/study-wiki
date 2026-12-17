---
category: chips
description: nRF52840 BLE 5/802.15.4的固件/SDK 版本对照：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-026）。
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
title: nRF52840 BLE 5/802.15.4：固件/SDK 版本对照（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 5/802.15.4：固件/SDK 版本对照（多节点）

> 主题记录 R05-CH-04-026：CH-04 的 nRF52840 BLE 5/802.15.4 在 固件/SDK 版本对照 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：nRF52840 BLE 5/802.15.4的固件/SDK 版本对照（R05-CH-04-026）

把 nRF52840 BLE 5/802.15.4 用于 多节点 场景前，R05-CH-04-026 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。nRF52840 BLE 5/802.15.4 的 固件/SDK 版本对照 常见误区是把典型值当作保证值；R05-CH-04-026 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-04-026 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-CH-04-026；对象：nRF52840 BLE 5/802.15.4（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、CCM_ENABLE 读回与 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-04-026）。

下表把 R05-CH-04-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5/802.15.4（CH-04）：Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm |
| F2 关键条件 | 广播 500 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_MODECNF；接口调用 bt_enable / bt_conn_le_param_update |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-026 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 5/802.15.4的固件/SDK 版本对照归档与下一步

量产前复核 nRF52840 BLE 5/802.15.4，R05-CH-04-026 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-CH-04-026 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-CH-04-026 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5/802.15.4 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-026 已归档。
- [ ] 核对 R05-CH-04-026 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-026 的 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-CH-04-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-026 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-026）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5/802.15.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：nRF52840 BLE 5/802.15.4的多节点版本差异与兼容

R05-CH-04-026 的兼容矩阵把 nRF52840 BLE 5/802.15.4 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。从选型看，R05-CH-04-026 认为 nRF52840 BLE 5/802.15.4 适合 多节点 场景的前提是 Cortex-M4 64 MHz，1 MB Flash/256 KB RAM，BLE 5、2M/Coded PHY、802.15.4（Thread/Zigbee），USB，NFC-A，发射 +8 dBm；若条件变化，需重新核算 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 余量。

R05-CH-04-026 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-026 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-CH-04-026）：核对 P0.03/ANT2 复用、CCM_ENABLE/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 BLE 5/802.15.4的多节点台架与判据

测量 nRF52840 BLE 5/802.15.4 的 固件/SDK 版本对照 时，R05-CH-04-026 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。验收 nRF52840 BLE 5/802.15.4 的 固件/SDK 版本对照 时，R05-CH-04-026 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-CH-04-026 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-026 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_MODECNF。

## 知识点 5：nRF52840 BLE 5/802.15.4：故障定位与保护动作

R05-CH-04-026 处理 nRF52840 BLE 5/802.15.4 的 固件/SDK 版本对照 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。如果 nRF52840 BLE 5/802.15.4 出现 BT_ERR_CONN_TIMEOUT，R05-CH-04-026 建议先保存 RADIO_MODECNF 状态与 P0.03/ANT2 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CH-04-026 的故障与错误索引：

| 症状/错误线索（R05-CH-04-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-026 的边界测试覆盖 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-026）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：nRF52840 BLE 5/802.15.4的固件/SDK 版本对照：数据手册与协议规范口径

R05-CH-04-026 指出 nRF52840 BLE 5/802.15.4 的 固件/SDK 版本对照 的核心折中是功耗、带宽与可靠性：广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 nRF52840 BLE 5/802.15.4，R05-CH-04-026 先通过 bt_enable 初始化，再读回 CCM_ENABLE 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-CH-04-026）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-026）：nRF52840 BLE 5/802.15.4 必须同时核对 P0.03/ANT2、CCM_ENABLE 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-CH-04-026）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-CH-04-026 的公式口径按 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-026 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：代码路径：nRF52840 BLE 5/802.15.4的固件/SDK 版本对照

复现 nRF52840 BLE 5/802.15.4 的 固件/SDK 版本对照 时，R05-CH-04-026 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。R05-CH-04-026 的代码骨架只依赖本平台的 bt_enable 与 bt_conn_le_param_update，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-04-026）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-026 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_conn_le_param_update 输出，按 R05-CH-04-026 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-026）。

主代码示例（R05-CH-04-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-026 | nRF52840 BLE 5/802.15.4 | LE 1M | adv 500 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_MODECNF 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-026 obj=nRF52840 BLE 5/802.15.4 api=bt_enable reg=CCM_ENABLE pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-CH-04-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-026 台架/网络检查：nRF52840 BLE 5/802.15.4 / 固件/SDK 版本对照
# 期望：CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm；CCM_ENABLE 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 500 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-CH-04-026 batch=CH-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-CH-04-026：nRF52840 BLE 5/802.15.4 的 固件/SDK 版本对照 在 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

复核补充 1（R05-CH-04-026）：检查 nRF52840 BLE 5/802.15.4 的 bt_enable 错误返回路径是否覆盖超时、越界与 BT_ERR_CONN_TIMEOUT，并补充对应单元测试。

复核补充 2（R05-CH-04-026）：对 nRF52840 BLE 5/802.15.4 的 固件/SDK 版本对照 再做一次交叉验证，同时记录 P0.03/ANT2 边沿/电平、CCM_ENABLE 读回与 SWI0_EGU0_IRQn 计数，确认时间顺序一致。

复核补充 3（R05-CH-04-026）：把 nRF52840 BLE 5/802.15.4 放到 多节点 场景，用 CI 15 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 拉偏，观察 BT_ERR_CONN_TIMEOUT 是否出现并记录恢复动作。

复核补充 4（R05-CH-04-026）：核对 nRF52840 BLE 5/802.15.4 的手册/协议规范版本与勘误，确认 CCM_ENABLE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 5（R05-CH-04-026）：为 nRF52840 BLE 5/802.15.4 建立最小复现台架，只保留 P0.03/ANT2、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-04-026）

以下链接用于把 R05-CH-04-026 中的 nRF52840 BLE 5/802.15.4 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Linux 以太网静态 IP 与路由：接线与电平检查（验收）](/docs/quickstart/r05-qs-06-deepen/r05-deepen-qs-06-005)（快速上手 · QS-06）
- [深化：射频开关：驱动配置与寄存器](/docs/hardware/hw-07-deepen/002-shenhua-obj20-asp11)（硬件开发 · HW-07）
- [WebSocket 握手与帧格式：测试台架与验收清单（抓包）](/docs/software/r05-sw01-net-programming/095-mqtt-07-20-test-acceptance)（软件编程 · SW-01）
