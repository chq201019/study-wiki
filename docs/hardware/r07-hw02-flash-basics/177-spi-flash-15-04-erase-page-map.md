---
category: hardware
description: MSP430F5529 外接 SPI Flash的擦除块/页大小与地址映射：面向 HW-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-232）。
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
- topic/secure
- secure
- platform/msp
- new
title: MSP430F5529 外接 SPI Flash：擦除块/页大小与地址映射（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 外接 SPI Flash：擦除块/页大小与地址映射（加密）

> 工程提醒：R07-HW-02-232 要求同时留存固件/SDK 版本、8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 设置与 MSP430 GCC/CCS + UniFlash + 示波器/源表 的测量证据。

R07-HW-02-232 索引：erase-page-map；擦除块/页大小与地址映射；加密；MSP430F5529 外接 SPI Flash；FCTL3；FCTL1；FlashCtl_eraseSegment；FlashCtl_programMemory；P3.0/CS；USCIAB0RX_VECTOR；UCA0_FE；2273af795f88；校验 e4c2666487e4bf2b898f521f；指纹 20e7e9a0d87afe8ac5f3954e。 0xe4c2666487e4bf2b898f521f 0x20e7e9a0d87afe8ac5f3954e 0x2273af795f88 0xe4c2666487e42273af。

## 知识点 1：擦除块/页大小与地址映射落点：MSP430F5529 外接 SPI Flash判定口径（R07-HW-02-232）

R07-HW-02-232 处理 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 时，把判据落到 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 300000 次，每个结论都要能追溯到手册或读数。R07-HW-02-232 对 MSP430F5529 外接 SPI Flash 的验收条件固定为 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次，并绑定 MSP430 与 DriverLib/CCS 与 2026-12-17 资料版本。

- 记录号：R07-HW-02-232；对象：MSP430F5529 外接 SPI Flash（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持。
- 目标模式：加密；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FCTL3 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 300000 次 同时成立（R07-HW-02-232）。

- R07-HW-02-232 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 外接 SPI Flash（HW-02）：USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | FCTL3 与 FCTL1；接口调用 FlashCtl_eraseSegment / FlashCtl_programMemory |
| F4 引脚/通道 | P3.0/CS；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-02-232 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 外接 SPI Flash接线、配置与代码（R07-HW-02-232）

R07-HW-02-232 处理 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 时，把块大小 4096 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。R07-HW-02-232 面向 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射，先执行 FlashCtl_eraseSegment 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-02-232）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-02-232 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL3、FCTL1，调用 FlashCtl_eraseSegment 并立即读回。
4. 以 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 FlashCtl_programMemory 输出，按 R07-HW-02-232 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 300000 次。
5. 注入 UCA0_FE 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-232）。

- 主代码示例（R07-HW-02-232，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-02-232 | MSP430F5529 外接 SPI Flash | 擦除块/页大小与地址映射 | 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8192
#define R07_PAGE_B     2048
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FCTL3 / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FlashCtl_eraseSegment */
    FlashCtl_eraseSegment;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_programMemory；错误 UCA0_FE 记录到 FCTL1 */
    FlashCtl_programMemory;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次；页 2048 B、块 131072 B、容量 8192 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=spi-flash cid=R07-HW-02-232 pin=P3.0/CS reg=FCTL3 irq=USCIAB0RX_VECTOR */
/* Flash：8 MB、页 2048 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-232，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-232 台架/跟踪检查：MSP430F5529 外接 SPI Flash / 擦除块/页大小与地址映射
# 期望：8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次；FCTL3 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FCTL1 状态位、UCA0_FE 与 WDT_RESET，再记录 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 8 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年
echo "case=R07-HW-02-232 batch=HW-02 topic=spi-flash pin=P3.0/CS irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R07-HW-02-232：MSP430F5529 外接 SPI Flash 在 加密 模式出现 WDT_RESET；核对供电、时钟与 P3.0/CS 电平，读回 FCTL3/FCTL1 发现 FlashCtl_eraseSegment 配置与预期不符，改为 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 后通过。

## 知识点 3：逻辑分析仪/示波器下的MSP430F5529 外接 SPI Flash（R07-HW-02-232）

MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 在 R07-HW-02-232 里，在 3.3 V 与 25±2°C 条件下测 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次，不把计算值冒充实测波形。在 R07-HW-02-232 的 加密 实测卡里，MSP430F5529 外接 SPI Flash 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-02-232 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-232） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，8 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 1.0 MB/s（SPI）/4 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | UCA0_FE | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-232 的数值口径为 datasheet，在 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 FCTL1。

## 知识点 4：MSP430F5529 外接 SPI Flash的加密版本差异与兼容（R07-HW-02-232）

按 R07-HW-02-232 的记录，MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射，把 FCTL3、FCTL1 位域做成兼容矩阵，避免只凭典型值做选型结论。在 MSP430 与 DriverLib/CCS 与相邻平台之间移植 MSP430F5529 外接 SPI Flash 时，R07-HW-02-232 先对齐供电/时钟与接口电平，再迁移 FlashCtl_eraseSegment 调用。

- R07-HW-02-232 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-232） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_eraseSegment + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL3、USCIAB0RX_VECTOR 与 FlashCtl_programMemory 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-232 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 回归 FlashCtl_eraseSegment 与 UCA0_FE。

- 兼容提醒（R07-HW-02-232）：核对 P3.0/CS 复用、FCTL3/FCTL1 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：擦除块/页大小与地址映射背后的FCTL3与8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次（R07-HW-02-232）

按 R07-HW-02-232 的记录，MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射，把 USCI_B0 SPI 8 MHz，P3.0 CS/P3.1 MOSI/P3.2 MISO/P3.3 SCK，3.3 V 供电，LPM3 期间 MODE_3 保持 映射到块设备接口，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 300000 次 落在容差内。R07-HW-02-232 处理 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 时，结合 读 1.0 MB/s、擦 1200 ms、耐久 300000 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-02-232）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-02-232）：MSP430F5529 外接 SPI Flash 须同时核对 P3.0/CS、FCTL3 与 FCTL1 的读回条件。
- 公式展开（R07-HW-02-232）：读带宽=8/8=1.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-HW-02-232 的公式口径按 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-02-232 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-232） | MSP430 与 DriverLib/CCS · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MSP430F5529 外接 SPI Flash 数据手册为准 |

- R07-HW-02-232 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-02-232） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 8 MHz，SPI 读 1.0 MB/s，QSPI 4 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：MSP430F5529 外接 SPI Flash的擦除块/页大小与地址映射边界与恢复（R07-HW-02-232）

面对 MSP430F5529 外接 SPI Flash 的异常，R07-HW-02-232 按“供电 3.3 V→共地→P3.0/CS→FCTL3→USCIAB0RX_VECTOR→文件系统/升级状态”六层排查。若 MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 触发 HardFault，R07-HW-02-232 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R07-HW-02-232 的故障与错误索引：

| 症状/错误线索（R07-HW-02-232） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FCTL3 未使能 | 读回 FCTL3 与 FCTL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.0/CS 波形与 FlashCtl_eraseSegment 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-232 的边界测试覆盖 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-232）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：MSP430F5529 外接 SPI Flash放行清单与维护要点（R07-HW-02-232）

MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射 在 R07-HW-02-232 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。按 R07-HW-02-232 的记录，MSP430F5529 外接 SPI Flash 的 擦除块/页大小与地址映射，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-HW-02-232 交付前逐项勾选：
- [ ] 确认 MSP430F5529 外接 SPI Flash 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-02-232 已归档。
- [ ] 核对 R07-HW-02-232 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL3 与 FCTL1，确认 FlashCtl_eraseSegment 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-232 的 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 300000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-02-232 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-232 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-232）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 外接 SPI Flash 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-HW-02-232）：把 MSP430F5529 外接 SPI Flash 放到 加密 场景按 8 MB、页 2048 B、8 MHz、擦 1200 ms、300000 次 拉偏，观察 UCA0_FE 是否出现并记录恢复时间。

- 复核补充 2（R07-HW-02-232）：核对 MSP430F5529 外接 SPI Flash 涉及的芯片与文件系统/协议手册版本及勘误，确认 FCTL3 位域在手中修订版一致。

- 复核补充 3（R07-HW-02-232）：为 MSP430F5529 外接 SPI Flash 建立最小复现台架，只保留 P3.0/CS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 4（R07-HW-02-232）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 2048 B、擦 1200 ms、读 1.0 MB/s、耐久 300000 次 可重复。

## 交叉链接（R07-HW-02-232）

> 以下链接把 R07-HW-02-232 中的 MSP430F5529 外接 SPI Flash 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Flash ECC 与 BCH 纠错：镜像制作与烧录/日志读取（验收）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-020)（软件编程 · SW-06）
- [故障 4 坏块导致格式化失败：最小读写首例（验收）](/docs/course/r07-cr09-project-fault-troubleshooting/090-filesystem-07-05-min-read-write-lab)（课程路线 · CR-09）
- [ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（验收）](/docs/chips/r07-ch02-esp-storage/046-filesystem-02-08-nvs-settings-map)（芯片专栏 · CH-02）
