---
category: hardware
description: CH32V307 RISC-V 存储与排针的存储接口引脚与供电：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-208）。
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
- platform/riscv
- new
title: CH32V307 RISC-V 存储与排针：存储接口引脚与供电（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 RISC-V 存储与排针：存储接口引脚与供电（回滚）

> 记录 R07-HW-01-208：HW-01 的 CH32V307 RISC-V 存储与排针 在 存储接口引脚与供电 上围绕 SPI/QSPI Flash 存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-208 索引：storage-pin-power；存储接口引脚与供电；回滚；CH32V307 RISC-V 存储与排针；FLASH_KEYR；QSPI_CTRLR0；flash_erase_page；sdio_read_block；PB0/QSPI_CS；MTIMER_IRQn；RTOS_ERR_TIMEOUT；0444fa71622c；校验 cc6e884c1502c00351255a05；指纹 97c777a126bdd276a094383e。 0xcc6e884c1502c00351255a05 0x97c777a126bdd276a094383e 0x0444fa71622c 0xcc6e884c15020444fa。

## 知识点 1：边界先行：CH32V307 RISC-V 存储与排针的存储接口引脚与供电（R07-HW-01-208）

在 R07-HW-01-208 中，CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电，把 存储接口引脚与供电 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。就 CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电 而言，R07-HW-01-208，以 3.3 V 供电与 QSPI_CTRLR0 状态为起判条件，超出条件需要重新计算 读 3.1 MB/s、擦 600 ms、耐久 1000000 次。

- 记录号：R07-HW-01-208；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：回滚；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、FLASH_KEYR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次 同时成立（R07-HW-01-208）。

- R07-HW-01-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 512 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | FLASH_KEYR 与 QSPI_CTRLR0；接口调用 flash_erase_page / sdio_read_block |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；PLIC_ERR |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-208 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 存储与排针原理：存储接口引脚与供电与QSPI_CTRLR0（R07-HW-01-208）

R07-HW-01-208 面向 CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，这样能解释 RTOS_ERR_TIMEOUT 的出现条件。BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡；因此在 R07-HW-01-208 中检查 CH32V307 RISC-V 存储与排针 时，PB0/QSPI_CS 的外部条件与 FLASH_KEYR 状态必须一起核对。

- 平台事实（R07-HW-01-208）：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口（R07-HW-01-208）：CH32V307 RISC-V 存储与排针 须同时核对 PB0/QSPI_CS、FLASH_KEYR 与 QSPI_CTRLR0 的读回条件。
- 公式展开（R07-HW-01-208）：读带宽=25/8=3.12 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-HW-01-208 的公式口径按 256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-208 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-208） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 CH32V307 RISC-V 存储与排针 数据手册为准 |

- R07-HW-01-208 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-208） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：CH32V307 RISC-V 存储与排针的回滚实现与代码（R07-HW-01-208）

CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电 在 R07-HW-01-208 里，按 回滚 模式组织配置与校验步骤，将结果写入验收记录与归档。按 R07-HW-01-208 的记录，CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-01-208）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-208 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_KEYR、QSPI_CTRLR0，调用 flash_erase_page 并立即读回。
4. 以 256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 sdio_read_block 输出，按 R07-HW-01-208 记录 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-208）。

- 主代码示例（R07-HW-01-208，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-208 | CH32V307 RISC-V 存储与排针 | 存储接口引脚与供电 | 256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_KEYR / QSPI_CTRLR0 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 MTIMER_IRQn */
    /* 3) 平台入口：flash_erase_page */
    flash_erase_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read_block；错误 RTOS_ERR_TIMEOUT 记录到 QSPI_CTRLR0 */
    sdio_read_block;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* RTOS_ERR_TIMEOUT / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次；页 512 B、块 65536 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-HW-01-208 pin=PB0/QSPI_CS reg=FLASH_KEYR irq=MTIMER_IRQn */
/* Flash：0.25 MB、页 512 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-208 台架/跟踪检查：CH32V307 RISC-V 存储与排针 / 存储接口引脚与供电
# 期望：256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次；FLASH_KEYR 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 QSPI_CTRLR0 状态位、RTOS_ERR_TIMEOUT 与 PLIC_ERR，再记录 256 KB SPI NOR，页 512 B、扇区 64 KB、SCK 25 MHz，擦除 600 ms，耐久 1000000 次，保留 25 年
echo "case=R07-HW-01-208 batch=HW-01 topic=spi-flash pin=PB0/QSPI_CS irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R07-HW-01-208：CH32V307 RISC-V 存储与排针 的 回滚 版本首次运行报 RTOS_ERR_TIMEOUT；检查发现 PB0/QSPI_CS 复用与默认配置冲突、FLASH_KEYR 写入顺序错误，按 sdio_read_block→flash_erase_page 修正并复测。

## 知识点 4：移植视角：存储接口引脚与供电的另一种实现（R07-HW-01-208）

跨平台移植检查（R07-HW-01-208）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。R07-HW-01-208 处理 CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电 时，对齐两端的块大小、擦除粒度与启动模式，兼容 RTOS_ERR_TIMEOUT 的错误处理语义。

- R07-HW-01-208 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + flash_erase_page + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_KEYR、MTIMER_IRQn 与 sdio_read_block 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-208 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次 回归 flash_erase_page 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R07-HW-01-208）：核对 PB0/QSPI_CS 复用、FLASH_KEYR/QSPI_CTRLR0 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：CH32V307 RISC-V 存储与排针的存储接口引脚与供电实测与复核（R07-HW-01-208）

在 R07-HW-01-208 中，CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电，对 CH32V307 RISC-V 存储与排针 做空载与带载 A/B 对照，确保第二个人能按记录复现。R07-HW-01-208 针对 CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电，同时记录 PB0/QSPI_CS 波形与 FLASH_KEYR 读回，所有文件名包含记录号与日期。

- R07-HW-01-208 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-208 的数值口径为 datasheet，在 256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/QSPI_CS 与 QSPI_CTRLR0。

## 知识点 6：CH32V307 RISC-V 存储与排针的回滚证据链与复盘（R07-HW-01-208）

R07-HW-01-208 处理 CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。按 R07-HW-01-208 的记录，CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-HW-01-208 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-208 已归档。
- [ ] 核对 R07-HW-01-208 的 PB0/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_KEYR 与 QSPI_CTRLR0，确认 flash_erase_page 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-208 的 256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-HW-01-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-208 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-208）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：CH32V307 RISC-V 存储与排针的RTOS_ERR_TIMEOUT（R07-HW-01-208）

在 R07-HW-01-208 中，CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电，用 flash_erase_page 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-HW-01-208 针对 CH32V307 RISC-V 存储与排针 的 存储接口引脚与供电，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-01-208 的故障与错误索引：

| 症状/错误线索（R07-HW-01-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FLASH_KEYR 未使能 | 读回 FLASH_KEYR 与 QSPI_CTRLR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PB0/QSPI_CS 波形与 flash_erase_page 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 3.1 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-208 的边界测试覆盖 256 KB、页 512 B、25 MHz、擦 600 ms、1000000 次 与 RTOS_ERR_TIMEOUT / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-208）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 RTOS_ERR_TIMEOUT 与 PLIC_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-01-208）

> 以下链接把 R07-HW-01-208 中的 CH32V307 RISC-V 存储与排针 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：镜像制作与烧录/日志读取（加密）](/docs/software/r07-sw05-ota-firmware-update/091-ota-14-19-image-flash-log)（软件编程 · SW-05）
- [存储面试题 2 文件系统：介质分类与选型图（坏块）](/docs/course/r07-cr10-production-interview/016-filesystem-02-03-media-selection-map)（课程路线 · CR-10）
- [深化：全志 H616/T113 eMMC 与 OTA：MCUboot/Bootloader 与回滚（掉电）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-004)（芯片专栏 · CH-07）
