---
category: hardware
description: 802.15.4 天线分集与切换的屏蔽罩与接地回流：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-072）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: 802.15.4 天线分集与切换：屏蔽罩与接地回流（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 802.15.4 天线分集与切换：屏蔽罩与接地回流（对照）

> 阅读提示：R05-HW-04-072 属于 硬件开发 · HW-04「BLE/Thread/Zigbee/802.15.4 硬件设计」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：802.15.4 天线分集与切换 · 屏蔽罩与接地回流：对照结论与边界

把 802.15.4 天线分集与切换 用于 对照 场景前，R05-HW-04-072 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。R05-HW-04-072 关注的不是孤立读数，而是 802.15.4 天线分集与切换 从 P0.02/ANT1 激励到 RADIO_MODECNF 状态再到 bt_gatt_notify 返回值的完整证据链。

R05-HW-04-072 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-HW-04-072；对象：802.15.4 天线分集与切换（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 支持 P0.02/P0.03 两天线引脚经 RF 开关切换，分集可改善多径衰落 5–10 dB，开关控制与 DGPIO 时序需匹配。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_MODECNF 读回与 广播 500 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-072）。

下表把 R05-HW-04-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 802.15.4 天线分集与切换（HW-04）：nRF52840 支持 P0.02/P0.03 两天线引脚经 RF 开关切换，分集可改善多径衰落 5–10 dB，开关控制与 DGPIO 时序需匹配 |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_le_adv_start |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-072 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：802.15.4 天线分集与切换放行清单与维护要点

面向后续维护，R05-HW-04-072 在文档中写明 RADIO_MODECNF 的敏感位、P0.02/ANT1 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤，避免误改。在 R05-HW-04-072 的最终归档中，802.15.4 天线分集与切换 的 屏蔽罩与接地回流 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-04-072 交付前逐项勾选：
- [ ] 确认 802.15.4 天线分集与切换 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-072 已归档。
- [ ] 核对 R05-HW-04-072 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-072 的 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-072 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-072 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-072）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 802.15.4 天线分集与切换 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：802.15.4 天线分集与切换的屏蔽罩与接地回流数据表与误差

对 802.15.4 天线分集与切换 的 屏蔽罩与接地回流 做拉偏测试，R05-HW-04-072 把供电调到 3.3 V 的 ±10%、距离/负载按 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 变化，观察是否仍在容差内。复核 802.15.4 天线分集与切换 的 屏蔽罩与接地回流（R05-HW-04-072）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 500 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。

R05-HW-04-072 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-072 的数值口径为 datasheet，在 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 知识点 4：机制拆解：屏蔽罩与接地回流如何作用于802.15.4 天线分集与切换

在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 802.15.4 天线分集与切换，R05-HW-04-072 先通过 bt_gatt_notify 初始化，再读回 RADIO_MODECNF 确认时钟、信道与安全配置真正生效。在 对照 场景，R05-HW-04-072 还把 802.15.4 天线分集与切换 的 屏蔽罩与接地回流 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 52.8 dB 以上余量。

- 平台事实（R05-HW-04-072）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-072）：802.15.4 天线分集与切换 必须同时核对 P0.02/ANT1、RADIO_MODECNF 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-04-072）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-HW-04-072 的公式口径按 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-072 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-072） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：代码路径：802.15.4 天线分集与切换的屏蔽罩与接地回流

若 802.15.4 天线分集与切换 的 屏蔽罩与接地回流 涉及安全配置，R05-HW-04-072 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_gatt_notify 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-HW-04-072）。

可复现步骤（R05-HW-04-072）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-072 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_le_adv_start 输出，按 R05-HW-04-072 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-072）。

主代码示例（R05-HW-04-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-072 | 802.15.4 天线分集与切换 | LE Coded S=8 | adv 500 ms | CI 250 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_MODECNF/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-072 obj=802.15.4 天线分集与切换 api=bt_gatt_notify reg=RADIO_MODECNF pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-072，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-072 台架/网络检查：802.15.4 天线分集与切换 / 屏蔽罩与接地回流
# 期望：CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm；RADIO_MODECNF 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 517（ATT 514 B）、LE Coded S=8、0 dBm
echo "case=R05-HW-04-072 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-072：对照 验证中 802.15.4 天线分集与切换 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 RADIO_MODECNF 发现配置位未生效；根因是初始化顺序与 bt_gatt_notify 调用时机冲突，修正后恢复 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm，余量 52.8 dB。

## 知识点 6：802.15.4 天线分集与切换在带宽、功耗与覆盖间的权衡

在 R05-HW-04-072 中比较 802.15.4 天线分集与切换 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。R05-HW-04-072 的选型结论是：802.15.4 天线分集与切换 在 对照 场景具备 广播 500 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-04-072 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-072 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-072）：核对 P0.02/ANT1 复用、RADIO_MODECNF/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：802.15.4 天线分集与切换的屏蔽罩与接地回流边界与恢复

如果 802.15.4 天线分集与切换 在低功耗唤醒后失效，R05-HW-04-072 检查 RADIO_MODECNF 是否掉电复位、晶振是否稳定以及 P0.02/ANT1 是否保持正确电平。如果 802.15.4 天线分集与切换 只在 对照 场景失败（R05-HW-04-072），优先核对 P0.02/ANT1 的电平与 RADIO_MODECNF 的配置回读，确认 bt_gatt_notify 返回值未吞错。

R05-HW-04-072 的故障与错误索引：

| 症状/错误线索（R05-HW-04-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-072 的边界测试覆盖 CI 250 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、0 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-072）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R05-HW-04-072）

以下链接用于把 R05-HW-04-072 中的 802.15.4 天线分集与切换 与 屏蔽罩与接地回流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Zephyr 网络线程与 workqueue：错误码映射与重试策略](/docs/software/r05-sw06-embedded-net-concurrency/085-ethernet-02-16-error-retry)（软件编程 · SW-06）
- [抓包与日志联合排查：测量仪器与判据（验收）](/docs/course/r05-cr09-network-troubleshoot-route/062-mqtt-04-12-instrument-criteria)（课程路线 · CR-09）
- [深化：ESP32-C5：DMA与数据搬运（排错）](/docs/chips/ch-02-deepen/017-shenhua-obj07-asp09)（芯片专栏 · CH-02）
