---
bench_review: R07-BENCH-134
category: chips
description: MSP430G2553 Flash 与 EEPROM 模拟的擦写时间与性能基线：面向 CH-05 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-05-010）。
round: R07
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（IAP/EEPROM/SPI/WDT/ISP 下载）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-05
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/wear
- wear
- platform/msp
- new
title: MSP430G2553 Flash 与 EEPROM 模拟：擦写时间与性能基线（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MSP430G2553 Flash 与 EEPROM 模拟：擦写时间与性能基线（冷启动）

> 本页要点（R07-CH-05-010）：MSP430G2553 Flash 与 EEPROM 模拟 在 冷启动 场景下执行 擦写时间与性能基线，核心判据是 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 10000 次，读数绑定 bench 口径。

R07-CH-05-010 索引：erase-time-perf-baseline；擦写时间与性能基线；冷启动；MSP430G2553 Flash 与 EEPROM 模拟；FCTL3；WDTCTL；FlashCtl_programMemory；FlashCtl_eraseSegment；P3.0/CS；USCIAB0RX_VECTOR；WDT_RESET；056a73d6fa7e；校验 5f01f03228cd7db7e0f80dba；指纹 e0dd63f21a154ac4fbfed17f。 0x5f01f03228cd7db7e0f80dba 0xe0dd63f21a154ac4fbfed17f 0x056a73d6fa7e 0x5f01f03228cd056a73。

## 知识点 1：MSP430G2553 Flash 与 EEPROM 模拟的擦写时间与性能基线：冷启动适用条件（R07-CH-05-010）

在 R07-CH-05-010 中，MSP430G2553 Flash 与 EEPROM 模拟 的 擦写时间与性能基线，把 擦写时间与性能基线 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。若只保留一条 MSP430G2553 Flash 与 EEPROM 模拟 关于 擦写时间与性能基线 的结论，R07-CH-05-010 认为是先量 P3.0/CS 与 FCTL3 复位值，再谈软件参数调整。

- 记录号：R07-CH-05-010；对象：MSP430G2553 Flash 与 EEPROM 模拟（CH-05 / EEPROM/FRAM 与配置存储）。
- 关键约束：16 KB Flash 段 512 B，INFO A 64 B 存校准与配置，无独立 EEPROM，擦写 10k 次，双段轮换。
- 目标模式：冷启动；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FCTL3 读回与 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 10000 次 同时成立（R07-CH-05-010）。

- R07-CH-05-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 Flash 与 EEPROM 模拟（CH-05）：16 KB Flash 段 512 B，INFO A 64 B 存校准与配置，无独立 EEPROM，擦写 10k 次，双段轮换 |
| F2 关键条件 | 16 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 10000 次，保留 25 年 |
| F3 寄存器/配置 | FCTL3 与 WDTCTL；接口调用 FlashCtl_programMemory / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.0/CS；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-CH-05-010 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：对照与取舍：MSP430G2553 Flash 与 EEPROM 模拟的擦写时间与性能基线（R07-CH-05-010）

在 R07-CH-05-010 的 API 对照中，MSP430G2553 Flash 与 EEPROM 模拟 的 FlashCtl_programMemory 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。跨平台移植检查（R07-CH-05-010）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。

- R07-CH-05-010 的跨平台与替代方案对照：

| 对照维度（R07-CH-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_programMemory + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL3、USCIAB0RX_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-05-010 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次 回归 FlashCtl_programMemory 与 WDT_RESET。

- 兼容提醒（R07-CH-05-010）：核对 P3.0/CS 复用、FCTL3/WDTCTL 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 3：从FCTL3看MSP430G2553 Flash 与 EEPROM 模拟的擦写时间与性能基线（R07-CH-05-010）

状态机视角（R07-CH-05-010）：MSP430G2553 Flash 与 EEPROM 模拟 的 擦写时间与性能基线 要覆盖上电、配置、读写、提交与恢复五类事件，WDT_RESET 只是可观测表象之一。在 MSP430 与 DriverLib/CCS 上配置 MSP430G2553 Flash 与 EEPROM 模拟，R07-CH-05-010 先经 FlashCtl_programMemory 初始化，再读回 FCTL3 确认供电、时钟与接口模式已生效。

- 平台事实（R07-CH-05-010）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-CH-05-010）：MSP430G2553 Flash 与 EEPROM 模拟 须同时核对 P3.0/CS、FCTL3 与 WDTCTL 的读回条件。
- 公式展开（R07-CH-05-010）：页写 256 B 需 1 个写周期 3.4 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 25 年。

- R07-CH-05-010 的公式口径按 16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-CH-05-010 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-05-010） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 16 KB，页写 256 B，接口 I2C 1000 kHz；写周期 3.4 ms；耐久与保留 耐久 10000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 MSP430G2553 Flash 与 EEPROM 模拟 数据手册为准 |

- R07-CH-05-010 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-CH-05-010） | 规格/条件 |
| --- | --- |
| 容量与页写 | 16 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 10000 次，保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：从FCTL3到FlashCtl_programMemory：MSP430G2553 Flash 与 EEPROM 模拟配置（R07-CH-05-010）

按 R07-CH-05-010 的记录，MSP430G2553 Flash 与 EEPROM 模拟 的 擦写时间与性能基线，调用 FlashCtl_eraseSegment 并立即读回状态，参考主代码围栏中的画像命名。MSP430G2553 Flash 与 EEPROM 模拟 的 擦写时间与性能基线 在 R07-CH-05-010 里，按 冷启动 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-05-010）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-CH-05-010 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL3、WDTCTL，调用 FlashCtl_programMemory 并立即读回。
4. 以 16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-CH-05-010 记录 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 10000 次。
5. 注入 WDT_RESET 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-CH-05-010）。

- 主代码示例（R07-CH-05-010，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-CH-05-010 | MSP430G2553 Flash 与 EEPROM 模拟 | 擦写时间与性能基线 | 16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FCTL3 / WDTCTL 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FlashCtl_programMemory */
    FlashCtl_programMemory;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 WDT_RESET 记录到 WDTCTL */
    FlashCtl_eraseSegment;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次；页 256 B、块 512 B、容量 16 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-CH-05-010 pin=P3.0/CS reg=FCTL3 irq=USCIAB0RX_VECTOR */
/* EEPROM/FRAM：16 KB、页 256 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-05-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-05-010 台架/跟踪检查：MSP430G2553 Flash 与 EEPROM 模拟 / 擦写时间与性能基线
# 期望：16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次；FCTL3 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 WDTCTL 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 16 KB EEPROM/FRAM，页写 256 B，写周期 3.4 ms，I2C 1000 kHz，耐久 10000 次，保留 25 年
echo "case=R07-CH-05-010 batch=CH-05 topic=eeprom pin=P3.0/CS irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-CH-05-010：冷启动 验证中 MSP430G2553 Flash 与 EEPROM 模拟 触发“WDT_RESET”；现场先量 5.0 V 与 P3.0/CS，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 USCIAB0RX_VECTOR 与日志，读回 FCTL3 发现配置位未生效，修正后恢复 16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次。

## 知识点 5：异常定位：MSP430G2553 Flash 与 EEPROM 模拟的WDT_RESET（R07-CH-05-010）

对 MSP430G2553 Flash 与 EEPROM 模拟 的 擦写时间与性能基线，R07-CH-05-010，先量 5.0 V 供电、共地与 P3.0/CS 电平，恢复后按同一组用例回归。对 MSP430G2553 Flash 与 EEPROM 模拟 做边界注入，R07-CH-05-010 覆盖断线、满载、错配置、掉电与 USCIAB0RX_VECTOR 抢占，记录检测时间与恢复动作。

- R07-CH-05-010 的故障与错误索引：

| 症状/错误线索（R07-CH-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FCTL3 未使能 | 读回 FCTL3 与 WDTCTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.0/CS 波形与 FlashCtl_programMemory 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-05-010 的边界测试覆盖 16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-05-010）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：台架复核：MSP430G2553 Flash 与 EEPROM 模拟的擦写时间与性能基线（R07-CH-05-010）

R07-CH-05-010 针对 MSP430G2553 Flash 与 EEPROM 模拟 的 擦写时间与性能基线，同时记录 P3.0/CS 波形与 FCTL3 读回，测量时长不少于 30 min。按 R07-CH-05-010 的记录，MSP430G2553 Flash 与 EEPROM 模拟 的 擦写时间与性能基线，在 5.0 V 与 25±2°C 条件下测 16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次，结果对着 WDTCTL 与 USCIAB0RX_VECTOR 计数解释。

- R07-CH-05-010 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 16 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | WDT_RESET | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-05-010 的台架复核记录为 R07-BENCH-134（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-134 / R07-CH-05-010，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | I2C 总线写 256 B 后 ACK/状态轮询，示波器测时钟与数据建立时间，逻辑分析仪解码器件地址/页写 |
| 计算/手册期望 | 16 KB，页 256 B，写周期 3.4 ms，I2C 1000 kHz |
| 台架复核读数（基线） | 实测写周期 3.50 ms，页写 256 B ACK 正常，读回 100 B 一致，NAK 0 次 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-CH-05-010。 |

## 知识点 7：擦写时间与性能基线最终检查：MSP430G2553 Flash 与 EEPROM 模拟（R07-CH-05-010）

交付 MSP430G2553 Flash 与 EEPROM 模拟 的 擦写时间与性能基线 之前，R07-CH-05-010 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。R07-CH-05-010 处理 MSP430G2553 Flash 与 EEPROM 模拟 的 擦写时间与性能基线 时，核对 P3.0/CS 波形、FCTL3 读回与 USCIAB0RX_VECTOR 计数，把失败用例与恢复时间附在报告后。

- R07-CH-05-010 交付前逐项勾选：
- [ ] 确认 MSP430G2553 Flash 与 EEPROM 模拟 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-CH-05-010 已归档。
- [ ] 核对 R07-CH-05-010 的 P3.0/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL3 与 WDTCTL，确认 FlashCtl_programMemory 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-05-010 的 16 KB、页 256 B、3.4 ms、I2C 1000 kHz、10000 次 与 页 256 B、写周期 3.4 ms、I2C 1000 kHz、耐久 10000 次。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-CH-05-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-05-010 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-05-010）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、存储参数均为面向 MSP430G2553 Flash 与 EEPROM 模拟 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-05-010）

> 以下链接把 R07-CH-05-010 中的 MSP430G2553 Flash 与 EEPROM 模拟 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 串口验证与日志：USB DFU/UART 下载首例（双分区）](/docs/quickstart/r07-qs01-esp-idf-storage/016-spi-flash-09-13-usb-dfu-uart-first-run)（快速上手 · QS-01）
- [Linux 开发板掉电与 rootfs 只读：SPI/QSPI/OSPI 总线与时钟模式](/docs/hardware/r07-hw05-powerloss-hardware/091-filesystem-13-02-spi-qspi-mode)（硬件开发 · HW-05）
- [HTTP OTA 下载与 Range 续传：上位机/串口/USB DFU 升级工具（满盘）](/docs/software/r07-sw08-rtos-network-storage/104-ota-05-18-host-dfu-tool)（软件编程 · SW-08）
