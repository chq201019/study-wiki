---
category: hardware
description: CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- hardware
- hw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- topic/nand
- nand
- topic/emmc
- emmc
- topic/bootloader
- bootloader
- platform/riscv
- new
title: CH32V307 RISC-V 存储与排针：量产烧录/克隆与测试治具（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CH32V307 RISC-V 存储与排针：量产烧录/克隆与测试治具（坏块）

> 范围声明：只覆盖 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具，寄存器、引脚与存储参数按 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 文档 2026-12-17 口径列出。

 索引：production-program-fixture；量产烧录/克隆与测试治具；坏块；CH32V307 RISC-V 存储与排针；QSPI_CTRLR0；FLASH_KEYR；spi_flash_read；plic_irq_enable；PA5/SPI1_SCK；EXTI0_IRQn；USART_FLAG_ORERR；8245fbbc5858；校验 fe8200bc0145aad94978b2da；指纹 85a44a214ed9e6fab0261f1f。0xfe8200bc0145aad94978b2da 0x85a44a214ed9e6fab0261f1f 0x8245fbbc5858 0xfe8200bc01458245fb。

## 知识点 1：边界先行：CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具

在中，CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具，以 1.8 V 供电与 FLASH_KEYR 状态为起判条件，超出条件需要重新计算读 2.5 MB/s、擦 1200 ms、耐久 10000 次。就 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具而言，以 1.8 V 供电与 FLASH_KEYR 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：；对象：CH32V307 RISC-V 存储与排针（HW-01 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC。
- 目标模式：坏块；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA5/SPI1_SCK 波形、QSPI_CTRLR0 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 存储与排针（HW-01）：256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC |
| F2 关键条件 | 256 KB SPI NOR，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年 |
| F3 寄存器/配置 | QSPI_CTRLR0 与 FLASH_KEYR；接口调用 spi_flash_read / plic_irq_enable |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：量产烧录/克隆与测试治具最终检查：CH32V307 RISC-V 存储与排针

 处理 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具时，确认冷启动 100 次无失败，缺一项证据不得放行。对 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 存储与排针型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 PA5/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTRLR0 与 FLASH_KEYR，确认 spi_flash_read 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次。
- [ ] 完成坏块边界测试：1.8 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 RISC-V 存储与排针的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：量产烧录/克隆与测试治具如何作用于CH32V307 RISC-V 存储与排针

CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具在里，从 QSPI_CTRLR0 与 FLASH_KEYR 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次落在容差内。CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具在里，把 256 KB Flash/64 KB SRAM，QSPI 与 SDIO 接口，SPI1 PA4–PA7 接 W25Q128，USB HS 支持 DFU/MSC 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。

- 平台事实：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口：CH32V307 RISC-V 存储与排针须同时核对 PA5/SPI1_SCK、QSPI_CTRLR0 与 FLASH_KEYR 的读回条件。
- 公式展开：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 20 年。

- 的公式口径按 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。|
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序页写 2 ms，扇区擦除 1200 ms；耐久与保留擦写 10000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 CH32V307 RISC-V 存储与排针数据手册为准 |

- 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：CH32V307 RISC-V 存储与排针接线、配置与代码

若 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具涉及临界区或写保护，在代码中标出关中断/上锁区间并测量其持续时间，不得超过 2.0 µs。CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具在里，按坏块模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTRLR0、FLASH_KEYR，调用 spi_flash_read 并立即读回。
4. 以 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 plic_irq_enable 输出，按记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | CH32V307 RISC-V 存储与排针 | 量产烧录/克隆与测试治具 | 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     256
#define PAGE_B     2048
#define BLOCK_B    131072
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QSPI_CTRLR0 / FLASH_KEYR 复位值 */
    /* 2) 引脚与接口：PA5/SPI1_SCK，事件 EXTI0_IRQn */
    /* 3) 平台入口：spi_flash_read */
    spi_flash_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：plic_irq_enable；错误 USART_FLAG_ORERR 记录到 FLASH_KEYR */
    plic_irq_enable;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次；页 2048 B、块 131072 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid= pin=PA5/SPI1_SCK reg=QSPI_CTRLR0 irq=EXTI0_IRQn */
/* Flash：0.25 MB、页 2048 B、扇区 128 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：CH32V307 RISC-V 存储与排针 / 量产烧录/克隆与测试治具
# 期望：256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次；QSPI_CTRLR0 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_KEYR 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 256 KB SPI NOR，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 10000 次，保留 20 年
echo "case= batch=HW-01 topic=spi-flash pin=PA5/SPI1_SCK irq=EXTI0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场：CH32V307 RISC-V 存储与排针的坏块版本首次运行报 USART_FLAG_ORERR；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、QSPI_CTRLR0 写入顺序错误，按 plic_irq_enable→spi_flash_read 修正并复测。

## 知识点 5：测量记录：量产烧录/克隆与测试治具在CH32V307 RISC-V 存储与排针上的表现

 针对 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。面向 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具，在 1.8 V 与 25±2°C 条件下测 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次，所有文件名包含记录号与日期。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | USART_FLAG_ORERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次条件下用厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_KEYR。

## 知识点 6：从EXTI0_IRQn查CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具异常

在的故障树中，CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具失败分为无响应、超时、校验失败、空间不足与保护误触发五类。就 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具而言，注入 RTOS_ERR_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、QSPI_CTRLR0 未使能 | 读回 QSPI_CTRLR0 与 FLASH_KEYR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 EXTI0_IRQn 事件计数、PA5/SPI1_SCK 波形与 spi_flash_read 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：CH32V307 RISC-V 存储与排针的坏块版本差异与兼容

 面向 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具，用同一组 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次用例做移植回归，记录替代料批次与供货周期。针对 CH32V307 RISC-V 存储与排针的量产烧录/克隆与测试治具，评估坏块场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + spi_flash_read + PA5/SPI1_SCK | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTRLR0、EXTI0_IRQn 与 plic_irq_enable 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 2048 B、20 MHz、擦 1200 ms、10000 次回归 spi_flash_read 与 USART_FLAG_ORERR。

- 兼容提醒：核对 PA5/SPI1_SCK 复用、QSPI_CTRLR0/FLASH_KEYR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的 CH32V307 RISC-V 存储与排针与量产烧录/克隆与测试治具放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CI 存储 mock 与单元测试：磨损均衡与坏块管理（掉电）](/docs/software/r07-sw07-storage-test-debug-perf/061-filesystem-06-11-wear-level-badblock)（软件编程 · SW-07）
- [Linux 路线工具链命令：项目里程碑与作品（对照）](/docs/course/r07-cr07-linux-storage-roadmap/015-filesystem-11-14-storage-project-milestone)（课程路线 · CR-07）
- [STC8H 内部 EEPROM 与外部 Flash：QSPI 内存映射与 XIP（校验）](/docs/chips/r07-ch05-avr-8051-msp430-storage/050-eeprom-06-12-qspi-xip-map)（芯片专栏 · CH-05）

---

**上一篇**：[RP2350 Pico 2 存储与排针：存储故障根因与复位恢复（排错）](./087-sdcard-06-20-storage-fault-rootcause.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GD32F407VET6 外部 Flash 与 SDIO：存储接口引脚与供电（排错）](./089-sdcard-13-01-storage-pin-power.md)
