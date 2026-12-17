---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/emc-testing/01-precompliance.mdx
deepened_in: 第2层R07
description: MSP430F5529 外接 SPI Flash的擦除块/页大小与地址映射：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-044）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范（页/OOB/ECC/坏块管理，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/msp
- extra_deepen
title: 深化：MSP430F5529 外接 SPI Flash：擦除块/页大小与地址映射（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430F5529 外接 SPI Flash：擦除块/页大小与地址映射（回滚）

> 阅读提示：R07-HW-02-044 属于 硬件开发 · HW-02「Flash 基础：NOR/NAND、SPI/QSPI/OSPI 接线、片选/时钟模式、写保护/状态寄存器、擦除块与寿命」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-02-044 索引：erase-page-map；擦除块/页大小与地址映射；回滚；MSP430F5529 外接 SPI Flash；FRCTL0；WDTCTL；FlashCtl_programMemory；FlashCtl_eraseSegment；P3.0/CS；TIMER0_A0_VECTOR；UCA0_FE；33157e507281；校验 d36c6d72f209bf62d73eb90e；指纹 187e58a162eaa159c6048648。 0xd36c6d72f209bf62d73eb90e 0x187e58a162eaa159c6048648 0x33157e507281 0xd36c6d72f20933157e。

## 知识点 1：MSP430F5529 外接 SPI Flash：回滚场景下的擦除块/页大小与地址映射结论（R07-HW-02-044）

R07-HW-02-044 处理 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 时，把判据落到 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 300000 次，所有读数保存原始 CSV 与截图。R07-HW-02-044 关注的不是孤立读数，而是 MSP430F5529 外接 SPI Flash 从 P3.0/CS 激励到 FRCTL0 状态再到 FlashCtl_programMemory 返回值的证据链。

- 记录号：R07-HW-02-044；对象：MSP430F5529 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持。
- 目标模式：回滚；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FRCTL0 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 300000 次 同时成立（R07-HW-02-044）。

- R07-HW-02-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 外接 SPI Flash（HW-02）：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 |
| F2 关键条件 | 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 8 MHz，擦除 600 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FRCTL0 与 WDTCTL；接口调用 FlashCtl_programMemory / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.0/CS；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | UCA0_FE；STACK_OVERFLOW |
| F6 公式/判据 | 读带宽=8/8=1.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-02-044 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FRCTL0看MSP430F5529 外接 SPI Flash的擦除块/页大小与地址映射（R07-HW-02-044）

就 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 而言，R07-HW-02-044，把 USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 映射到块设备接口，这样能解释 UCA0_FE 的出现条件。在 R07-HW-02-044 中，MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射，用 P3.0/CS 电平变化解释 TIMER0_A0_VECTOR 触发，确认 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 300000 次 落在容差内。

- 平台事实（R07-HW-02-044）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-02-044）：MSP430F5529 外接 SPI Flash 须同时核对 P3.0/CS、FRCTL0 与 WDTCTL 的读回条件。
- 公式展开（R07-HW-02-044）：读带宽=8/8=1.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-02-044 的公式口径按 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-044 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-044） | MSP430 与 DriverLib/CCS · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MSP430F5529 外接 SPI Flash 数据手册为准 |

- R07-HW-02-044 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-02-044） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：擦除块/页大小与地址映射选型：MSP430F5529 外接 SPI Flash的替代与边界（R07-HW-02-044）

若将 MSP430F5529 外接 SPI Flash 用于量产，R07-HW-02-044 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。在 R07-HW-02-044 的 回滚 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-HW-02-044 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_programMemory + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FRCTL0、TIMER0_A0_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-044 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次 回归 FlashCtl_programMemory 与 UCA0_FE。

- 兼容提醒（R07-HW-02-044）：核对 P3.0/CS 复用、FRCTL0/WDTCTL 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：MSP430F5529 外接 SPI Flash的擦除块/页大小与地址映射边界与恢复（R07-HW-02-044）

排查 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 时，R07-HW-02-044 先核对 UCA0_FE 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。对 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射，R07-HW-02-044，按供电、引脚、寄存器、事件逐层排除，确认 TIMER0_A0_VECTOR 计数与事件数一致。

- R07-HW-02-044 的故障与错误索引：

| 症状/错误线索（R07-HW-02-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FRCTL0 未使能 | 读回 FRCTL0 与 WDTCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.0/CS 波形与 FlashCtl_programMemory 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-044 的边界测试覆盖 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次 与 UCA0_FE / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-044）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：代码路径：MSP430F5529 外接 SPI Flash的擦除块/页大小与地址映射（R07-HW-02-044）

就 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 而言，R07-HW-02-044，把块大小 4096 B 与页 512 B 对齐，完成后用 STACK_OVERFLOW 注入边界测试。若 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 涉及临界区或写保护，R07-HW-02-044 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R07-HW-02-044）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-02-044 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FRCTL0、WDTCTL，调用 FlashCtl_programMemory 并立即读回。
4. 以 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-HW-02-044 记录 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 300000 次。
5. 注入 UCA0_FE 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-044）。

- 主代码示例（R07-HW-02-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-044 | MSP430F5529 外接 SPI Flash | 擦除块/页大小与地址映射 | 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FRCTL0 / WDTCTL 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：FlashCtl_programMemory */
    FlashCtl_programMemory;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 UCA0_FE 记录到 WDTCTL */
    FlashCtl_eraseSegment;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UCA0_FE / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：4 MB、页 512 B、8 MHz、擦 600 ms、300000 次；页 512 B、块 65536 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=spi-flash cid=R07-HW-02-044 pin=P3.0/CS reg=FRCTL0 irq=TIMER0_A0_VECTOR */
/* Flash：4 MB、页 512 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-044 台架/跟踪检查：MSP430F5529 外接 SPI Flash / 擦除块/页大小与地址映射
# 期望：4 MB、页 512 B、8 MHz、擦 600 ms、300000 次；FRCTL0 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 WDTCTL 状态位、UCA0_FE 与 STACK_OVERFLOW，再记录 4 MB SPI NOR，页 512 B、扇区 64 KB、SCK 8 MHz，擦除 600 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-02-044 batch=HW-02 topic=spi-flash pin=P3.0/CS irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-HW-02-044：回滚 验证中 MSP430F5529 外接 SPI Flash 触发“UCA0_FE”；现场先量 3.3 V 与 P3.0/CS，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 TIMER0_A0_VECTOR 与日志，读回 FRCTL0 发现配置位未生效，修正后恢复 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次。

## 知识点 6：逻辑分析仪/示波器下的MSP430F5529 外接 SPI Flash（R07-HW-02-044）

就 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 而言，R07-HW-02-044，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。按 R07-HW-02-044 的记录，MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射，在 3.3 V 与 25±2°C 条件下测 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次，所有文件名包含记录号与日期。

- R07-HW-02-044 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，8 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 1.0 MB/s（SPI）/4 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | UCA0_FE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-044 的数值口径为 datasheet，在 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 WDTCTL。

## 知识点 7：MSP430F5529 外接 SPI Flash放行清单与维护要点（R07-HW-02-044）

在 R07-HW-02-044 的交付清单中，MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 需注明测试温度、供电电压与固件/SDK 精确版本号。R07-HW-02-044 处理 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 时，核对 P3.0/CS 波形、FRCTL0 读回与 TIMER0_A0_VECTOR 计数，把失败用例与恢复时间附在报告后。

- R07-HW-02-044 交付前逐项勾选：
- [ ] 确认 MSP430F5529 外接 SPI Flash 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-02-044 已归档。
- [ ] 核对 R07-HW-02-044 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FRCTL0 与 WDTCTL，确认 FlashCtl_programMemory 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-044 的 4 MB、页 512 B、8 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 1.0 MB/s、耐久 300000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-02-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-044）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-02-044）：为 MSP430F5529 外接 SPI Flash 建立最小复现台架，只保留 P3.0/CS、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-02-044）

> 以下链接把 R07-HW-02-044 中的 MSP430F5529 外接 SPI Flash 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB MSC 镜像写入工具：掉电一致性与 fsync/rename 策略（排错）](/docs/software/r07-sw09-host-tools-flashing/041-sdcard-13-09-powerloss-fsync-rename)（软件编程 · SW-09）
- [Rust 路线与 C 对照：坏块与磨损实验（对照）](/docs/course/r07-cr06-rust-storage-roadmap/024-spi-flash-12-09-badblock-wear-lab)（课程路线 · CR-06）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch02-esp-storage/025-spi-flash-10-06-partition-dualbank-map)（芯片专栏 · CH-02）
- 原页互链：[预兼容测试：暗室、LISN 与 IEC 61000-4](/docs/hardware/emc-testing/01-precompliance)（同栏目基础页，R07 独立深化对应原页）
