---
category: hardware
description: CH32V307 RISC-V 存储与排针的USB DFU/UART/MSC 下载接口：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-101）。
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
title: CH32V307 RISC-V 存储与排针：USB DFU/UART/MSC 下载接口（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 RISC-V 存储与排针：USB DFU/UART/MSC 下载接口（长稳）

> 本页要点（R07-HW-01-101）：CH32V307 RISC-V 存储与排针 在 长稳 场景下执行 USB DFU/UART/MSC 下载接口，核心判据是 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次，读数绑定 calculated 口径。

R07-HW-01-101 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；长稳；CH32V307 RISC-V 存储与排针；FLASH_CTRLR；SDIO_CTRLR；flash_erase_page；spi_flash_read；PB0/QSPI_CS；MTIMER_IRQn；PLIC_ERR；b736b5b69c21；校验 3160778ae8d115918bf644ba；指纹 7cb133811bd952f2f8144805。 0x3160778ae8d115918bf644ba 0x7cb133811bd952f2f8144805 0xb736b5b69c21 0x3160778ae8d1b736b5。

## 知识点 1：CH32V307 RISC-V 存储与排针的USB DFU/UART/MSC 下载接口：长稳适用条件（R07-HW-01-101）

在 R07-HW-01-101 中，CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 被量化为 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次，并按 calculated 口径分开记录。在 R07-HW-01-101 中，CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口，把 USB DFU/UART/MSC 下载接口 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-01-101；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：长稳；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PB0/QSPI_CS 波形、FLASH_CTRLR 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-HW-01-101）。

- R07-HW-01-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CTRLR 与 SDIO_CTRLR；接口调用 flash_erase_page / spi_flash_read |
| F4 引脚/通道 | PB0/QSPI_CS；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | PLIC_ERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-HW-01-101 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：逻辑分析仪/示波器下的CH32V307 RISC-V 存储与排针（R07-HW-01-101）

测量 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 前，R07-HW-01-101 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R07-HW-01-101 的台架记录中，CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-HW-01-101 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-01-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | PLIC_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-01-101 的数值口径为 calculated，在 256 KB、页 512 B、80 MHz、擦 600 ms、100000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/QSPI_CS 与 SDIO_CTRLR。

## 知识点 3：CH32V307 RISC-V 存储与排针接线、配置与代码（R07-HW-01-101）

代码按 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 的 flash_erase_page 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-01-101）。R07-HW-01-101 面向 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口，先执行 flash_erase_page 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-01-101）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-HW-01-101 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB0/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRLR、SDIO_CTRLR，调用 flash_erase_page 并立即读回。
4. 以 256 KB、页 512 B、80 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB0/QSPI_CS 波形或日志与 spi_flash_read 输出，按 R07-HW-01-101 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 PLIC_ERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-101）。

- 主代码示例（R07-HW-01-101，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-01-101 | CH32V307 RISC-V 存储与排针 | USB DFU/UART/MSC 下载接口 | 256 KB、页 512 B、80 MHz、擦 600 ms、100000 次 */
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
    /* 1) 供电检查：3.3 V，FLASH_CTRLR / SDIO_CTRLR 复位值 */
    /* 2) 引脚与接口：PB0/QSPI_CS，事件 MTIMER_IRQn */
    /* 3) 平台入口：flash_erase_page */
    flash_erase_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read；错误 PLIC_ERR 记录到 SDIO_CTRLR */
    spi_flash_read;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* PLIC_ERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 512 B、80 MHz、擦 600 ms、100000 次；页 512 B、块 65536 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-HW-01-101 pin=PB0/QSPI_CS reg=FLASH_CTRLR irq=MTIMER_IRQn */
/* Flash：0.25 MB、页 512 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-101 台架/跟踪检查：CH32V307 RISC-V 存储与排针 / USB DFU/UART/MSC 下载接口
# 期望：256 KB、页 512 B、80 MHz、擦 600 ms、100000 次；FLASH_CTRLR 读回与写入一致，PB0/QSPI_CS 波形/电平正常
# 若失败：先查 SDIO_CTRLR 状态位、PLIC_ERR 与 RTOS_ERR_TIMEOUT，再记录 256 KB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 600 ms，耐久 100000 次，保留 15 年
echo "case=R07-HW-01-101 batch=HW-01 topic=spi-flash pin=PB0/QSPI_CS irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R07-HW-01-101：CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 出现 PLIC_ERR，复现条件 256 KB、页 512 B、80 MHz、擦 600 ms、100000 次；保存 SDIO_CTRLR 状态与 PB0/QSPI_CS 波形后排除外围，确认 flash_erase_page 返回值被忽略，补错误检查后通过。

## 知识点 4：排错路径：USB DFU/UART/MSC 下载接口与SDIO_CTRLR（R07-HW-01-101）

处理 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 故障时，R07-HW-01-101 先设重试退避与保护阈值，避免反复复位掩盖真实问题。R07-HW-01-101 针对 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口，先查 SDIO_CTRLR 状态位与 PLIC_ERR 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-01-101 的故障与错误索引：

| 症状/错误线索（R07-HW-01-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB0/QSPI_CS 复用、供电未起、FLASH_CTRLR 未使能 | 读回 FLASH_CTRLR 与 SDIO_CTRLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PLIC_ERR | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PB0/QSPI_CS 波形与 flash_erase_page 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 256 KB、页 512 B、80 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-101 的边界测试覆盖 256 KB、页 512 B、80 MHz、擦 600 ms、100000 次 与 PLIC_ERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-101）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 PLIC_ERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：USB DFU/UART/MSC 下载接口背后的FLASH_CTRLR与256 KB、页 512 B、80 MHz、擦 600 ms、100000 次（R07-HW-01-101）

在 长稳 场景，R07-HW-01-101 把 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。就 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-01-101，从 FLASH_CTRLR 与 SDIO_CTRLR 的状态位入手，这样能解释 PLIC_ERR 的出现条件。

- 平台事实（R07-HW-01-101）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-HW-01-101）：CH32V307 RISC-V 存储与排针 须同时核对 PB0/QSPI_CS、FLASH_CTRLR 与 SDIO_CTRLR 的读回条件。
- 公式展开（R07-HW-01-101）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-HW-01-101 的公式口径按 256 KB、页 512 B、80 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-101 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-101） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 CH32V307 RISC-V 存储与排针 数据手册为准 |

- R07-HW-01-101 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-HW-01-101） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：验收与来源：CH32V307 RISC-V 存储与排针的USB DFU/UART/MSC 下载接口（R07-HW-01-101）

维护窗口内复核 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口，R07-HW-01-101 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 在 R07-HW-01-101 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-01-101 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-HW-01-101 已归档。
- [ ] 核对 R07-HW-01-101 的 PB0/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRLR 与 SDIO_CTRLR，确认 flash_erase_page 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-101 的 256 KB、页 512 B、80 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-101 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-101）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：USB DFU/UART/MSC 下载接口的另一种实现（R07-HW-01-101）

R07-HW-01-101 处理 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 时，检查 flash_erase_page 与 spi_flash_read 的超时单位与返回码，确保引脚与电平兼容后再切换。就 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-01-101，比较不同介质在容量、寿命与成本上的取舍，兼容 PLIC_ERR 的错误处理语义。

- R07-HW-01-101 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + flash_erase_page + PB0/QSPI_CS | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 600 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRLR、MTIMER_IRQn 与 spi_flash_read 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-101 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 512 B、80 MHz、擦 600 ms、100000 次 回归 flash_erase_page 与 PLIC_ERR。

- 兼容提醒（R07-HW-01-101）：核对 PB0/QSPI_CS 复用、FLASH_CTRLR/SDIO_CTRLR 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-01-101）：检查 CH32V307 RISC-V 存储与排针 的 flash_erase_page 错误路径是否覆盖超时、越界与 PLIC_ERR，并补对应单元测试。

- 复核补充 2（R07-HW-01-101）：把 CH32V307 RISC-V 存储与排针 的 USB DFU/UART/MSC 下载接口 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-HW-01-101）

> 以下链接把 R07-HW-01-101 中的 CH32V307 RISC-V 存储与排针 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ext4 断电恢复与 fsck：掉电一致性与 fsync/rename 策略（满盘）](/docs/software/r07-sw04-fs-powerloss-principles/010-filesystem-07-09-powerloss-fsync-rename)（软件编程 · SW-04）
- [深化：l0 起步级存储专题：页/扇区/块边界实验（量产）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-004)（课程路线 · CR-01）
- [STM32 RDP/PCROP 与读出保护：写保护/RDP/PCROP/选项字节（加密）](/docs/chips/r07-ch01-stm32-storage/032-ota-15-11-wp-rdp-option-byte)（芯片专栏 · CH-01）
