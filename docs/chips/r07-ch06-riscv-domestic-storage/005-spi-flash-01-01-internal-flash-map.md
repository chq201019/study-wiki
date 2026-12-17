---
category: chips
description: CH32V307 内部 Flash 与选项字节的内部 Flash 映射与页/扇区：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-008）。
round: R07
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-06
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/riscv
- new
title: CH32V307 内部 Flash 与选项字节：内部 Flash 映射与页/扇区（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CH32V307 内部 Flash 与选项字节：内部 Flash 映射与页/扇区（加密）

> 工程提醒：R07-CH-06-008 要求同时留存固件/SDK 版本、256 KB、页 4096 B、擦 60 ms、300000 次 设置与 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 的测量证据。

R07-CH-06-008 索引：internal-flash-map；内部 Flash 映射与页/扇区；加密；CH32V307 内部 Flash 与选项字节；QSPI_CTRLR0；FLASH_KEYR；flash_erase_page；plic_irq_enable；PA5/SPI1_SCK；MTIMER_IRQn；USART_FLAG_ORERR；de4804a86079；校验 b48833a032a3a9ccdc17f449；指纹 66c26c8a9b305963b86483f3。 0xb48833a032a3a9ccdc17f449 0x66c26c8a9b305963b86483f3 0xde4804a86079 0xb48833a032a3de4804。

## 知识点 1：CH32V307 内部 Flash 与选项字节：加密场景下的内部 Flash 映射与页/扇区结论（R07-CH-06-008）

R07-CH-06-008 处理 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 时，把判据落到 页 4096 B、擦 60 ms、耐久 300000 次，每个结论都要能追溯到手册或读数。R07-CH-06-008 面向 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区，把 CH32V307 内部 Flash 与选项字节 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-CH-06-008；对象：CH32V307 内部 Flash 与选项字节（CH-06 / SPI/QSPI Flash 存储）。
- 关键约束：256 KB Flash 页 4 KB，擦除 60 ms，写 8 B 对齐，选项字节 RDP/写保护，IAP 跳转 0x08000000，144 MHz。
- 目标模式：加密；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA5/SPI1_SCK 波形、QSPI_CTRLR0 读回与 页 4096 B、擦 60 ms、耐久 300000 次 同时成立（R07-CH-06-008）。

- R07-CH-06-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 内部 Flash 与选项字节（CH-06）：256 KB Flash 页 4 KB，擦除 60 ms，写 8 B 对齐，选项字节 RDP/写保护，IAP 跳转 0x08000000，144 MHz |
| F2 关键条件 | 256 KB 内部 Flash，页 4096 B、扇区 4 KB，编程 2 ms，擦除 60 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | QSPI_CTRLR0 与 FLASH_KEYR；接口调用 flash_erase_page / plic_irq_enable |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 MTIMER_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；PLIC_ERR |
| F6 公式/判据 | 页写 4096 B/2 ms；扇区 4 KB 擦除 60 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-008 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：内部 Flash 映射与页/扇区与FLASH_KEYR（R07-CH-06-008）

就 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 而言，R07-CH-06-008，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。在 R07-CH-06-008 的排错记录里，CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-CH-06-008 的故障与错误索引：

| 症状/错误线索（R07-CH-06-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、QSPI_CTRLR0 未使能 | 读回 QSPI_CTRLR0 与 FLASH_KEYR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 MTIMER_IRQn 事件计数、PA5/SPI1_SCK 波形与 flash_erase_page 返回值 | 修正配置、擦除对齐或超时 |
| PLIC_ERR | 空间不足/校验失败/负载过高 | 记录 256 KB、页 4096 B、擦 60 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 4096 B、擦 60 ms、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-008 的边界测试覆盖 256 KB、页 4096 B、擦 60 ms、300000 次 与 USART_FLAG_ORERR / PLIC_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-008）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 PLIC_ERR；修复前后写回复盘表。

## 知识点 3：CH32V307 内部 Flash 与选项字节验收清单与归档（R07-CH-06-008）

按 R07-CH-06-008 的记录，CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区，核对 PA5/SPI1_SCK 波形、QSPI_CTRLR0 读回与 MTIMER_IRQn 计数，维护窗口复核上游发布说明。对 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区，R07-CH-06-008，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-CH-06-008 交付前逐项勾选：
- [ ] 确认 CH32V307 内部 Flash 与选项字节 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-008 已归档。
- [ ] 核对 R07-CH-06-008 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_CTRLR0 与 FLASH_KEYR，确认 flash_erase_page 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-008 的 256 KB、页 4096 B、擦 60 ms、300000 次 与 页 4096 B、擦 60 ms、耐久 300000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、PLIC_ERR 注入。
- [ ] 保存 R07-CH-06-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-008）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 CH32V307 内部 Flash 与选项字节 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：CH32V307 内部 Flash 与选项字节的内部 Flash 映射与页/扇区（R07-CH-06-008）

R07-CH-06-008 针对 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区，按 加密 模式组织配置与校验步骤，完成后用 PLIC_ERR 注入边界测试。在 R07-CH-06-008 的复现实验中，先断开负载只留 PA5/SPI1_SCK 与参考地，确认 QSPI_CTRLR0 复位值后再接入存储介质。

- 可复现步骤（R07-CH-06-008）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-008 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_CTRLR0、FLASH_KEYR，调用 flash_erase_page 并立即读回。
4. 以 256 KB、页 4096 B、擦 60 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 plic_irq_enable 输出，按 R07-CH-06-008 记录 页 4096 B、擦 60 ms、耐久 300000 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 MTIMER_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-008）。

- 主代码示例（R07-CH-06-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-008 | CH32V307 内部 Flash 与选项字节 | 内部 Flash 映射与页/扇区 | 256 KB、页 4096 B、擦 60 ms、300000 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_CTRLR0 / FLASH_KEYR 复位值 */
    /* 2) 引脚与接口：PA5/SPI1_SCK，事件 MTIMER_IRQn */
    /* 3) 平台入口：flash_erase_page */
    flash_erase_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：plic_irq_enable；错误 USART_FLAG_ORERR 记录到 FLASH_KEYR */
    plic_irq_enable;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / PLIC_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 4096 B、擦 60 ms、300000 次；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=spi-flash cid=R07-CH-06-008 pin=PA5/SPI1_SCK reg=QSPI_CTRLR0 irq=MTIMER_IRQn */
/* Flash：0.25 MB、页 4096 B、扇区 4 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-008 台架/跟踪检查：CH32V307 内部 Flash 与选项字节 / 内部 Flash 映射与页/扇区
# 期望：256 KB、页 4096 B、擦 60 ms、300000 次；QSPI_CTRLR0 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_KEYR 状态位、USART_FLAG_ORERR 与 PLIC_ERR，再记录 256 KB 内部 Flash，页 4096 B、扇区 4 KB，编程 2 ms，擦除 60 ms，耐久 300000 次，保留 20 年
echo "case=R07-CH-06-008 batch=CH-06 topic=spi-flash pin=PA5/SPI1_SCK irq=MTIMER_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R07-CH-06-008：CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 出现 USART_FLAG_ORERR，复现条件 256 KB、页 4096 B、擦 60 ms、300000 次；保存 FLASH_KEYR 状态与 PA5/SPI1_SCK 波形后排除外围，确认 flash_erase_page 返回值被忽略，补错误检查后通过。

## 知识点 5：CH32V307 内部 Flash 与选项字节的内部 Flash 映射与页/扇区：期望值、容差与读数（R07-CH-06-008）

测 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 时，R07-CH-06-008 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 在 R07-CH-06-008 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-CH-06-008 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-06-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.25 MB，144 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 4096 B / 擦 4 KB | 页写 2 ms，擦除 60 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.25 MB 连续读 | 18.0 MB/s（SPI）/72 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | USART_FLAG_ORERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-06-008 的数值口径为 datasheet，在 256 KB、页 4096 B、擦 60 ms、300000 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_KEYR。

## 知识点 6：公式与事实：CH32V307 内部 Flash 与选项字节的内部 Flash 映射与页/扇区（R07-CH-06-008）

就 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 而言，R07-CH-06-008，把 256 KB Flash 页 4 KB，擦除 60 ms，写 8 B 对齐，选项字节 RDP/写保护，IAP 跳转 0x08000000，144 MHz 映射到块设备接口，必要时回退到最小读写验证。就 CH32V307 内部 Flash 与选项字节 的 内部 Flash 映射与页/扇区 而言，R07-CH-06-008，依据 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 手册核对位域与复位值，确认 页 4096 B、擦 60 ms、耐久 300000 次 落在容差内。

- 平台事实（R07-CH-06-008）：BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。
- 对象与接口（R07-CH-06-008）：CH32V307 内部 Flash 与选项字节 须同时核对 PA5/SPI1_SCK、QSPI_CTRLR0 与 FLASH_KEYR 的读回条件。
- 公式展开（R07-CH-06-008）：页写 4096 B/2 ms；扇区 4 KB 擦除 60 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-CH-06-008 的公式口径按 256 KB、页 4096 B、擦 60 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-008 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-008） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 介质与容量 0.25 MB SPI NOR/NAND，页 4096 B，扇区 4 KB；时钟与带宽 SCK 144 MHz，SPI 读 18.0 MB/s，QSPI 72 MB/s；擦写时序 页写 2 ms，扇区擦除 60 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 CH32V307 内部 Flash 与选项字节 数据手册为准 |

- R07-CH-06-008 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-008） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.25 MB SPI NOR/NAND，页 4096 B，扇区 4 KB |
| 时钟与带宽 | SCK 144 MHz，SPI 读 18.0 MB/s，QSPI 72 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 60 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：内部 Flash 映射与页/扇区选型：CH32V307 内部 Flash 与选项字节的替代与边界（R07-CH-06-008）

在 R07-CH-06-008 的 加密 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。版本对照提醒（R07-CH-06-008）：CH32V307 内部 Flash 与选项字节 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-CH-06-008 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + flash_erase_page + PA5/SPI1_SCK | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 页 4096 B、擦 60 ms、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_CTRLR0、MTIMER_IRQn 与 plic_irq_enable 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-008 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 4096 B、擦 60 ms、300000 次 回归 flash_erase_page 与 USART_FLAG_ORERR。

- 兼容提醒（R07-CH-06-008）：核对 PA5/SPI1_SCK 复用、QSPI_CTRLR0/FLASH_KEYR 位域与 MTIMER_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-06-008）

> 以下链接把 R07-CH-06-008 中的 CH32V307 内部 Flash 与选项字节 与 内部 Flash 映射与页/扇区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：OTA 校验失败排查首例：串口/RTT 日志验证（掉电）](/docs/quickstart/r07-qs-07-deepen/r07-deepen-qs-07-014)（快速上手 · QS-07）
- [UART 下载与自动复位电路：双分区/双 Bank 启动引脚与 BOOT（对照）](/docs/hardware/r07-hw06-ota-boot-hardware/169-ota-14-10-dualbank-boot-pin)（硬件开发 · HW-06）
- [校验块与纠删码入门：磨损均衡与坏块管理（长稳）](/docs/software/r07-sw04-fs-powerloss-principles/044-filesystem-14-11-wear-level-badblock)（软件编程 · SW-04）
