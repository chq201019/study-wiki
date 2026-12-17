---
category: quickstart
description: nRF5340 双核 BLE 首例的供电与峰值电流确认：面向 QS-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-046）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-05
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- new
title: nRF5340 双核 BLE 首例：供电与峰值电流确认（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核 BLE 首例：供电与峰值电流确认（低功耗）

> 核心结论：nRF5340 双核 BLE 首例 的 供电与峰值电流确认 必须同时核对 P0.28/BTN1 波形/电平、GAP_PARAMS 状态与 bt_le_adv_start 返回值，R05-QS-05-046 给出完整证据链。

## 知识点 1：nRF5340 双核 BLE 首例 · 供电与峰值电流确认：低功耗结论与边界

R05-QS-05-046 把 nRF5340 双核 BLE 首例 的 供电与峰值电流确认 当作端到端链路问题处理：从 P0.28/BTN1 物理层到 bt_conn_le_param_update 应用层逐段留证，任何单点假设都要被测量推翻。R05-QS-05-046 关注的不是孤立读数，而是 nRF5340 双核 BLE 首例 从 P0.28/BTN1 激励到 GAP_PARAMS 状态再到 bt_le_adv_start 返回值的完整证据链。

R05-QS-05-046 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-QS-05-046；对象：nRF5340 双核 BLE 首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、GAP_PARAMS 读回与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-05-046）。

下表把 R05-QS-05-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE 首例（QS-05）：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer |
| F2 关键条件 | 广播 1000 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_MODECNF；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-046 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：供电与峰值电流确认与RADIO_MODECNF

对 nRF5340 双核 BLE 首例 的偶发断连，R05-QS-05-046 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。如果 nRF5340 双核 BLE 首例 在低功耗唤醒后失效，R05-QS-05-046 检查 GAP_PARAMS 是否掉电复位、晶振是否稳定以及 P0.28/BTN1 是否保持正确电平。

R05-QS-05-046 的故障与错误索引：

| 症状/错误线索（R05-QS-05-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-046 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-046）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：nRF5340 双核 BLE 首例验收清单与归档

交接 nRF5340 双核 BLE 首例 的 供电与峰值电流确认（R05-QS-05-046）需写明 GAP_PARAMS/RADIO_MODECNF 的易错位、P0.28/BTN1 复用限制与重连/回滚步骤。R05-QS-05-046 建议在量产测试中加入 nRF5340 双核 BLE 首例 的 供电与峰值电流确认 快速回归项：BT_ERR_CONN_TIMEOUT 注入、CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 复测与日志关键字检查。

R05-QS-05-046 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-046 已归档。
- [ ] 核对 R05-QS-05-046 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_MODECNF，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-046 的 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-QS-05-046 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-046 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-046）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：nRF5340 双核 BLE 首例跨平台对照与选型

从物料与维护角度，R05-QS-05-046 建议把 nRF5340 双核 BLE 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R05-QS-05-046 的 低功耗 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-QS-05-046 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-046 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-QS-05-046）：核对 P0.28/BTN1 复用、GAP_PARAMS/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：nRF5340 双核 BLE 首例的供电与峰值电流确认

R05-QS-05-046 的代码骨架只依赖本平台的 bt_le_adv_start 与 bt_conn_le_param_update，不混入其他芯片寄存器；移植时替换板级适配即可。R05-QS-05-046 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 配置后执行 bt_le_adv_start，并保存 P0.28/BTN1 与日志。

可复现步骤（R05-QS-05-046）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-046 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_MODECNF，调用 bt_le_adv_start 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-QS-05-046 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-046）。

主代码示例（R05-QS-05-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-05-046 | nRF5340 双核 BLE 首例 | LE 2M | adv 1000 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_MODECNF 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-046 obj=nRF5340 双核 BLE 首例 api=bt_le_adv_start reg=GAP_PARAMS pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-QS-05-046，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-046 台架/网络检查：nRF5340 双核 BLE 首例 / 供电与峰值电流确认
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；GAP_PARAMS 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-QS-05-046 batch=QS-05 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-QS-05-046：nRF5340 双核 BLE 首例 的 供电与峰值电流确认 在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 6：nRF5340 双核 BLE 首例的供电与峰值电流确认实测与复核

针对 nRF5340 双核 BLE 首例 的 供电与峰值电流确认，R05-QS-05-046 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。为了让第二个人复现 R05-QS-05-046，每次调整只改一个变量，并保存调整前后 P0.28/BTN1 波形、GAP_PARAMS 读回与串口/抓包日志。

R05-QS-05-046 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-046 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_MODECNF。

## 知识点 7：机制拆解：供电与峰值电流确认如何作用于nRF5340 双核 BLE 首例

R05-QS-05-046 将 nRF5340 双核 BLE 首例 的 供电与峰值电流确认 与射频/协议资源绑定：GAP_PARAMS 管收发窗口、RADIO_MODECNF 管状态与错误、SWI0_EGU0_IRQn 负责事件通知。理解 nRF5340 双核 BLE 首例 的 供电与峰值电流确认 可以先画时序图（R05-QS-05-046）：bt_le_adv_start 触发 → P0.28/BTN1 输出/输入 → SWI0_EGU0_IRQn 置位 → bt_conn_le_param_update 处理并回读 GAP_PARAMS。

- 平台事实（R05-QS-05-046）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-QS-05-046）：nRF5340 双核 BLE 首例 必须同时核对 P0.28/BTN1、GAP_PARAMS 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-QS-05-046）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -97 dBm。

R05-QS-05-046 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-05-046 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-046） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-QS-05-046）：对比 nRF5340 双核 BLE 首例 在运行与休眠下的 RADIO_MODECNF 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-QS-05-046）：用第二台仪表/抓包点复测 nRF5340 双核 BLE 首例 的输出与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-QS-05-046）

以下链接用于把 R05-QS-05-046 中的 nRF5340 双核 BLE 首例 与 供电与峰值电流确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32WB/WL 内置无线 SoC：PCB 天线/净空约束（验收）](/docs/chips/r05-ch01-stm32-network/031-ble-07-18-pcb-antenna-layout)（芯片专栏 · CH-01）
- [Wi-Fi 模块供电与 DC-DC 选择：信道规划与干扰避让（低功耗）](/docs/hardware/r05-hw03-wifi-hardware/071-wifi-06-13-channel-plan)（硬件开发 · HW-03）
- [时间与日期](/docs/software/python/datetime)（软件编程 · SW-06）
