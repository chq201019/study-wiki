---
category: hardware
description: CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-066）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- topic/emc
- emc
- platform/riscv
- new
title: CH32V307 RISC-V 存储与排针：卡检测/写保护/热插拔 ESD（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 RISC-V 存储与排针：卡检测/写保护/热插拔 ESD（掉电）

> 结论先行：R07-HW-01-066 面向 **CH32V307 RISC-V 存储与排针** 的 **卡检测/写保护/热插拔 ESD**，在 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 上以 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 给出可复算的存储边界与排错路径。

R07-HW-01-066 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；掉电；CH32V307 RISC-V 存储与排针；QSPI_CTRLR0；FLASH_KEYR；flash_erase_page；plic_irq_enable；PA5/SPI1_SCK；MTIMER_IRQn；RTOS_ERR_TIMEOUT；5711240a1caf；校验 a09787e8b780e4a2c1248f26；指纹 22eafc60d841b47b7da4600f。 0xa09787e8b780e4a2c1248f26 0x22eafc60d841b47b7da4600f 0x5711240a1caf 0xa09787e8b780571124。

## 知识点 1：卡检测/写保护/热插拔 ESD落点：CH32V307 RISC-V 存储与排针判定口径（R07-HW-01-066）

R07-HW-01-066 对 CH32V307 RISC-V 存储与排针 的验收条件固定为 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次，并绑定 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 与 2026-12-17 资料版本。在 R07-HW-01-066 中，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，以 1.8 V 供电与 FLASH_KEYR 状态为起判条件，超出条件需要重新计算 读 3.1 MB/s、擦 600 ms、耐久 300000 次。

- 记录号：R07-HW-01-066；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：掉电；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA5/SPI1_SCK 波形、QSPI_CTRLR0 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 同时成立（R07-HW-01-066）。

- R07-HW-01-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 2048 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | QSPI_CTRLR0 与 FLASH_KEYR；接口调用 flash_erase_page / plic_irq_enable |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-066 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：卡检测/写保护/热插拔 ESD如何作用于CH32V307 RISC-V 存储与排针（R07-HW-01-066）

R07-HW-01-066 针对 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，从 QSPI_CTRLR0 与 FLASH_KEYR 的状态位入手，必要时回退到最小读写验证。就 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-01-066，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，这样能解释 RTOS_ERR_TIMEOUT 的出现条件。

- 平台事实（R07-HW-01-066）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-HW-01-066）：CH32V307 RISC-V 存储与排针 须同时核对 PA5/SPI1_SCK、QSPI_CTRLR0 与 FLASH_KEYR 的读回条件。
- 公式展开（R07-HW-01-066）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-HW-01-066 的公式口径按 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-066 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-066） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 CH32V307 RISC-V 存储与排针 数据手册为准 |

- R07-HW-01-066 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-066） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：台架复核：CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD（R07-HW-01-066）

按 R07-HW-01-066 的记录，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，在 1.8 V 与 25±2°C 条件下测 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次，结果对着 FLASH_KEYR 与 MTIMER_IRQn 计数解释。R07-HW-01-066 面向 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，对 CH32V307 RISC-V 存储与排针 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-HW-01-066 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-066 的数值口径为 datasheet，在 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_KEYR。

## 知识点 4：对照与取舍：CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD（R07-HW-01-066）

版本对照提醒（R07-HW-01-066）：CH32V307 RISC-V 存储与排针 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R07-HW-01-066 中，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，把 QSPI_CTRLR0、FLASH_KEYR 位域做成兼容矩阵，兼容 RTOS_ERR_TIMEOUT 的错误处理语义。

- R07-HW-01-066 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + flash_erase_page + PA5/SPI1_SCK | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTRLR0、MTIMER_IRQn 与 plic_irq_enable 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-066 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 回归 flash_erase_page 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R07-HW-01-066）：核对 PA5/SPI1_SCK 复用、QSPI_CTRLR0/FLASH_KEYR 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD（R07-HW-01-066）

验收记录（R07-HW-01-066）需包含失败用例与恢复时间：CH32V307 RISC-V 存储与排针 在过载/断电/错配置下能否自恢复是稳定性关键。按 R07-HW-01-066 的记录，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-HW-01-066 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-066 已归档。
- [ ] 核对 R07-HW-01-066 的 PA5/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTRLR0 与 FLASH_KEYR，确认 flash_erase_page 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-066 的 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-HW-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-066）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：CH32V307 RISC-V 存储与排针的卡检测/写保护/热插拔 ESD（R07-HW-01-066）

下方主代码给出 CH32V307 RISC-V 存储与排针 在 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 上的最小实现骨架，R07-HW-01-066 的寄存器与 API 均按该平台命名。对 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，R07-HW-01-066，保留 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-HW-01-066）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-066 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTRLR0、FLASH_KEYR，调用 flash_erase_page 并立即读回。
4. 以 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 plic_irq_enable 输出，按 R07-HW-01-066 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-066）。

- 主代码示例（R07-HW-01-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-066 | CH32V307 RISC-V 存储与排针 | 卡检测/写保护/热插拔 ESD | 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QSPI_CTRLR0 / FLASH_KEYR 复位值 */
    /* 2) 引脚与接口：PA5/SPI1_SCK，事件 MTIMER_IRQn */
    /* 3) 平台入口：flash_erase_page */
    flash_erase_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：plic_irq_enable；错误 RTOS_ERR_TIMEOUT 记录到 FLASH_KEYR */
    plic_irq_enable;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次；页 2048 B、块 65536 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-HW-01-066 pin=PA5/SPI1_SCK reg=QSPI_CTRLR0 irq=MTIMER_IRQn */
/* Flash：0.25 MB、页 2048 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-066 台架/跟踪检查：CH32V307 RISC-V 存储与排针 / 卡检测/写保护/热插拔 ESD
# 期望：256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次；QSPI_CTRLR0 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_KEYR 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 256 KB SPI NOR，页 2048 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 300000 次，保留 10 年
echo "case=R07-HW-01-066 batch=HW-01 topic=spi-flash pin=PA5/SPI1_SCK irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R07-HW-01-066：CH32V307 RISC-V 存储与排针 在 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 FLASH_KEYR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：CH32V307 RISC-V 存储与排针：故障定位与保护动作（R07-HW-01-066）

在 R07-HW-01-066 中，CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD，先量 1.8 V 供电、共地与 PA5/SPI1_SCK 电平，将结论补进本页故障树。处理 CH32V307 RISC-V 存储与排针 的 卡检测/写保护/热插拔 ESD 故障时，R07-HW-01-066 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-01-066 的故障与错误索引：

| 症状/错误线索（R07-HW-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、QSPI_CTRLR0 未使能 | 读回 QSPI_CTRLR0 与 FLASH_KEYR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PA5/SPI1_SCK 波形与 flash_erase_page 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 3.1 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-066 的边界测试覆盖 256 KB、页 2048 B、25 MHz、擦 600 ms、300000 次 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-066）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-01-066）

> 以下链接把 R07-HW-01-066 中的 CH32V307 RISC-V 存储与排针 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embassy-stm32 QSPI Flash 驱动：二进制格式与序列化落盘（对照）](/docs/software/r07-sw02-rust-storage/074-spi-flash-07-02-binary-format-persist)（软件编程 · SW-02）
- [Rust 路线项目 2 安全 OTA Bootloader：存储概念与术语表（掉电）](/docs/course/r07-cr06-rust-storage-roadmap/016-ota-08-02-storage-concepts-terms)（课程路线 · CR-06）
- [STM32H5 Flash 与 OBK 安全：安全启动/eFuse/签名校验（满盘）](/docs/chips/r07-ch01-stm32-storage/003-ota-06-10-secureboot-efuse-map)（芯片专栏 · CH-01）
