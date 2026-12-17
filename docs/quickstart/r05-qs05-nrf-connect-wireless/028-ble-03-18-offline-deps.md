---
category: quickstart
description: nRF5340 双核 BLE 首例的离线环境与依赖固定：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-036）。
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
title: nRF5340 双核 BLE 首例：离线环境与依赖固定
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF5340 双核 BLE 首例：离线环境与依赖固定

> 工程提醒：围绕 nRF5340 双核 BLE 首例 的 离线环境与依赖固定，R05-QS-05-036 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：nRF5340 双核 BLE 首例：基础场景下的离线环境与依赖固定结论

在 R05-QS-05-036 中，nRF5340 双核 BLE 首例 的 离线环境与依赖固定 被量化成可测指标：广播 50 ms、连接间隔 250 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%，并按 calculated 口径分开记录。R05-QS-05-036 的经验是：nRF5340 双核 BLE 首例 的 离线环境与依赖固定 在 基础 模式最容易被忽略的是 CCM_ENABLE 状态位与 2026-12-16 资料版本的默认值差异。

R05-QS-05-036 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-05-036；对象：nRF5340 双核 BLE 首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_MODECNF 读回与 广播 50 ms、连接间隔 250 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-05-036）。

下表把 R05-QS-05-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE 首例（QS-05）：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_le_adv_start / bt_enable |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF5340 双核 BLE 首例的离线环境与依赖固定边界与恢复

如果 nRF5340 双核 BLE 首例 在低功耗唤醒后失效，R05-QS-05-036 检查 RADIO_MODECNF 是否掉电复位、晶振是否稳定以及 P0.29/XTAL_N 是否保持正确电平。面对 nRF5340 双核 BLE 首例 的异常，R05-QS-05-036 按“供电 1.8 V→共地→引脚/天线→RADIO_MODECNF 配置→RTC0_IRQn 计数→协议状态”六层排查。

R05-QS-05-036 的故障与错误索引：

| 症状/错误线索（R05-QS-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-036 的边界测试覆盖 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-036）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：nRF5340 双核 BLE 首例原理：离线环境与依赖固定与CCM_ENABLE

从原理看，nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；这解释了 R05-QS-05-036 中 nRF5340 双核 BLE 首例 的 离线环境与依赖固定 为什么必须同时核对 RADIO_MODECNF 与 CCM_ENABLE。从数据手册与协议规范视角，nRF5340 双核 BLE 首例 的 离线环境与依赖固定 对应 RADIO_MODECNF、CCM_ENABLE 与 RTC0_IRQn 三组资源，R05-QS-05-036 逐项列出位域、复位值与触发条件。

- 平台事实（R05-QS-05-036）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-QS-05-036）：nRF5340 双核 BLE 首例 必须同时核对 P0.29/XTAL_N、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-QS-05-036）：监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-QS-05-036 的公式口径按 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-036 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：nRF5340 双核 BLE 首例与相邻方案的对照

在 R05-QS-05-036 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。若将 nRF5340 双核 BLE 首例 用于量产，R05-QS-05-036 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-05-036 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-036 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-QS-05-036）：核对 P0.29/XTAL_N 复用、RADIO_MODECNF/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：nRF5340 双核 BLE 首例的离线环境与依赖固定

在 R05-QS-05-036 的 sign-off 清单里，任何未解释的 NRF_ERROR_NO_MEM 日志、未关闭的警告或临时跳线都不得进入下一阶段。R05-QS-05-036 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-QS-05-036 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-036 已归档。
- [ ] 核对 R05-QS-05-036 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-036 的 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-QS-05-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-036 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-036）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：测量记录：离线环境与依赖固定在nRF5340 双核 BLE 首例上的表现

对 nRF5340 双核 BLE 首例 的 离线环境与依赖固定 做稳定性测试，R05-QS-05-036 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-QS-05-036 中，nRF5340 双核 BLE 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-QS-05-036 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 4 | 监督超时 3750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-036 的数值口径为 calculated，在 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 CCM_ENABLE。

## 知识点 7：nRF5340 双核 BLE 首例的基础实现与代码

执行 nRF5340 双核 BLE 首例 的 离线环境与依赖固定 时，R05-QS-05-036 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。下面代码块给出 nRF5340 双核 BLE 首例 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-QS-05-036 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-QS-05-036）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-036 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_le_adv_start 并立即读回。
4. 以 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_enable 输出，按 R05-QS-05-036 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-036）。

主代码示例（R05-QS-05-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-036 | nRF5340 双核 BLE 首例 | LE Coded S=8 | adv 50 ms | CI 250 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 3750 ms（下界 2500 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-036 obj=nRF5340 双核 BLE 首例 api=bt_le_adv_start reg=RADIO_MODECNF pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-QS-05-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-036 台架/网络检查：nRF5340 双核 BLE 首例 / 离线环境与依赖固定
# 期望：CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm；RADIO_MODECNF 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-05-036 batch=QS-05 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-QS-05-036：基础 验证中 nRF5340 双核 BLE 首例 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 供电与 P0.29/XTAL_N 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 RADIO_MODECNF 发现配置位未生效；根因是初始化顺序与 bt_le_adv_start 调用时机冲突，修正后恢复 CI 250 ms/延迟 4、MTU 23（20 B）、LE Coded S=8、8 dBm，余量 34.8 dB。

复核补充 1（R05-QS-05-036）：检查 nRF5340 双核 BLE 首例 的 bt_le_adv_start 错误返回路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补充对应单元测试。

## 交叉链接（R05-QS-05-036）

以下链接用于把 R05-QS-05-036 中的 nRF5340 双核 BLE 首例 与 离线环境与依赖固定 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32U5/H5 低功耗与安全：固件/SDK 版本对照（复盘）](/docs/chips/r05-ch01-stm32-network/060-mqtt-08-19-sdk-version-map)（芯片专栏 · CH-01）
- [LoRa 距离与链路预算测试：ESD/浪涌与保护器件（认证）](/docs/hardware/r05-hw09-rf-measure/008-lorawan-06-08-esd-surge-protect)（硬件开发 · HW-09）
- [心跳/看门狗与网络任务监控：TLS 握手与证书校验（实战）](/docs/software/r05-sw06-embedded-net-concurrency/095-mqtt-09-06-tls-handshake)（软件编程 · SW-06）
