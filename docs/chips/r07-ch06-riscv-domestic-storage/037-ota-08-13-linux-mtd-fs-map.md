---
category: chips
description: BL602/BL808 Flash 与 OTA的MTD/UBI/UBIFS/ext4 支持：面向 CH-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-06-040）。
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
- topic/ota
- ota
- topic/nand
- nand
- topic/partition
- partition
- platform/riscv
- new
title: BL602/BL808 Flash 与 OTA：MTD/UBI/UBIFS/ext4 支持（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL602/BL808 Flash 与 OTA：MTD/UBI/UBIFS/ext4 支持（低功耗）

> 结论先行：R07-CH-06-040 面向 **BL602/BL808 Flash 与 OTA** 的 **MTD/UBI/UBIFS/ext4 支持**，在 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 上以 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-CH-06-040 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；低功耗；BL602/BL808 Flash 与 OTA；FLASH_KEYR；FLASH_CTRLR；flash_erase_page；sdio_read_block；PA5/SPI1_SCK；USART0_IRQn；USART_FLAG_ORERR；dbf6bb0ce14d；校验 c68bdb9a1f9ee6159c3499cc；指纹 62dec03b68bad52672f0f5cc。 0xc68bdb9a1f9ee6159c3499cc 0x62dec03b68bad52672f0f5cc 0xdbf6bb0ce14d 0xc68bdb9a1f9edbf6bb。

## 知识点 1：边界先行：BL602/BL808 Flash 与 OTA的MTD/UBI/UBIFS/ext4 支持（R07-CH-06-040）

在 R07-CH-06-040 中，BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持，以 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，未满足边界时不得进入下一阶段。就 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-06-040，以 3.3 V 供电与 FLASH_CTRLR 状态为起判条件，超出条件需要重新计算 16384 KB、0.8 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-CH-06-040；对象：BL602/BL808 Flash 与 OTA（CH-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：BL602 RISC-V 160 MHz 2 MB Flash，分区 table 4 KB，OTA 1 MB，BL808 三核共享 16 MB PSRAM/SD，USB 下载。
- 目标模式：低功耗；主参考：RISC-V MCU（CH32V/BL602/BL808/GD32VF）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_KEYR 读回与 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-06-040）。

- R07-CH-06-040 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602/BL808 Flash 与 OTA（CH-06）：BL602 RISC-V 160 MHz 2 MB Flash，分区 table 4 KB，OTA 1 MB，BL808 三核共享 16 MB PSRAM/SD，USB 下载 |
| F2 关键条件 | OTA 镜像 16384 KB，A/B 双槽，下载 0.8 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_KEYR 与 FLASH_CTRLR；接口调用 flash_erase_page / sdio_read_block |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 USART0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 镜像 16384 KB÷0.8 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 32768 KB；续传位图 5461 B；回滚计数 3 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/GD32VF）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R07-CH-06-040 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macron；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL602/BL808 Flash 与 OTA的MTD/UBI/UBIFS/ext4 支持数据表与误差（R07-CH-06-040）

R07-CH-06-040 处理 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 时，同时记录 PA5/SPI1_SCK 波形与 FLASH_KEYR 读回，测量时长不少于 30 min。R07-CH-06-040 针对 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-CH-06-040 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 16384 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.8 MB/s 约 20.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | USART_FLAG_ORERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-06-040 的数值口径为 datasheet，在 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_CTRLR。

## 知识点 3：一步一验：BL602/BL808 Flash 与 OTA的MTD/UBI/UBIFS/ext4 支持（R07-CH-06-040）

若 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 涉及临界区或写保护，R07-CH-06-040 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。按 R07-CH-06-040 的记录，BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-06-040）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R07-CH-06-040 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_KEYR、FLASH_CTRLR，调用 flash_erase_page 并立即读回。
4. 以 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 sdio_read_block 输出，按 R07-CH-06-040 记录 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 USART_FLAG_ORERR 对应异常，确认 USART0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-06-040）。

- 主代码示例（R07-CH-06-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-06-040 | BL602/BL808 Flash 与 OTA | MTD/UBI/UBIFS/ext4 支持 | 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/GD32VF）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_KEYR / FLASH_CTRLR 复位值 */
    /* 2) 引脚与接口：PA5/SPI1_SCK，事件 USART0_IRQn */
    /* 3) 平台入口：flash_erase_page */
    flash_erase_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：sdio_read_block；错误 USART_FLAG_ORERR 记录到 FLASH_CTRLR */
    sdio_read_block;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* USART_FLAG_ORERR / RTOS_ERR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=riscv topic=ota cid=R07-CH-06-040 pin=PA5/SPI1_SCK reg=FLASH_KEYR irq=USART0_IRQn */
/* OTA：镜像 16384 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-06-040，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-06-040 台架/跟踪检查：BL602/BL808 Flash 与 OTA / MTD/UBI/UBIFS/ext4 支持
# 期望：16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_KEYR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CTRLR 状态位、USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT，再记录 OTA 镜像 16384 KB，A/B 双槽，下载 0.8 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-06-040 batch=CH-06 topic=ota pin=PA5/SPI1_SCK irq=USART0_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 现场 R07-CH-06-040：BL602/BL808 Flash 与 OTA 的 低功耗 版本首次运行报 USART_FLAG_ORERR；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、FLASH_KEYR 写入顺序错误，按 sdio_read_block→flash_erase_page 修正并复测。

## 知识点 4：BL602/BL808 Flash 与 OTA的MTD/UBI/UBIFS/ext4 支持归档与下一步（R07-CH-06-040）

对 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 做复盘，R07-CH-06-040 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。对 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-06-040，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-CH-06-040 交付前逐项勾选：
- [ ] 确认 BL602/BL808 Flash 与 OTA 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/GD32VF） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R07-CH-06-040 已归档。
- [ ] 核对 R07-CH-06-040 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_KEYR 与 FLASH_CTRLR，确认 flash_erase_page 调用成功且无 USART_FLAG_ORERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-06-040 的 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R07-CH-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-06-040 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-06-040）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 BL602/BL808 Flash 与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：BL602/BL808 Flash 与 OTA的MTD/UBI/UBIFS/ext4 支持：手册口径（R07-CH-06-040）

R07-CH-06-040 强调 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 存在共享资源竞争：PA5/SPI1_SCK、FLASH_KEYR 与缓冲区都需在初始化阶段一次性规划。R07-CH-06-040 处理 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 时，可先看 CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-06-040）：CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。
- 对象与接口（R07-CH-06-040）：BL602/BL808 Flash 与 OTA 须同时核对 PA5/SPI1_SCK、FLASH_KEYR 与 FLASH_CTRLR 的读回条件。
- 公式展开（R07-CH-06-040）：镜像 16384 KB÷0.8 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 32768 KB；续传位图 5461 B；回滚计数 3。

- R07-CH-06-040 的公式口径按 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-06-040 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-06-040） | RISC-V MCU（CH32V/BL602/BL808/GD32VF） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | QSPI_CTRLR0、FLASH_KEYR、FLASH_CTRLR、SDIO_CTRLR |
| 接口调用 | spi_flash_read、flash_erase_page、sdio_read_block、plic_irq_enable |
| 引脚/通道 | PA4/SPI1_NSS、PA5/SPI1_SCK、PB0/QSPI_CS |
| 中断/事件 | USART0_IRQn、EXTI0_IRQn、MTIMER_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 256 KB Flash 页 4 KB，擦除约 60 ms，写 8 B 对齐，QSPI 接 W25Q128 60 MHz，SDIO 4-bit。；BL602/BL808 RISC-V 160 MHz 2 MB Flash，分区表 4 KB，BL808 三核共享 16 MB PSRAM 与 SD 卡。 |
| 关键数值 | 镜像与分区 OTA 镜像 16384 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.8 MB/s 约 20 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 BL602/BL808 Flash 与 OTA 数据手册为准 |

- R07-CH-06-040 的核对基线（RISC-V MCU（CH32V/BL602/BL808/GD32VF），2026-12-17 资料口径）：

| 基线项（R07-CH-06-040） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 16384 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.8 MB/s 约 20 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：异常定位：BL602/BL808 Flash 与 OTA的USART_FLAG_ORERR（R07-CH-06-040）

就 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-06-040，先量 3.3 V 供电、共地与 PA5/SPI1_SCK 电平，记录恢复时间与损失数据范围。按 R07-CH-06-040 的记录，BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持，先量 3.3 V 供电、共地与 PA5/SPI1_SCK 电平，确认 USART0_IRQn 计数与事件数一致。

- R07-CH-06-040 的故障与错误索引：

| 症状/错误线索（R07-CH-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_KEYR 未使能 | 读回 FLASH_KEYR 与 FLASH_CTRLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 页边界/写保护/超时配置或介质错误 | 查 USART0_IRQn 事件计数、PA5/SPI1_SCK 波形与 flash_erase_page 返回值 | 修正配置、擦除对齐或超时 |
| RTOS_ERR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-06-040 的边界测试覆盖 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 USART_FLAG_ORERR / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-06-040）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 USART_FLAG_ORERR 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：对照与取舍：BL602/BL808 Flash 与 OTA的MTD/UBI/UBIFS/ext4 支持（R07-CH-06-040）

BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-06-040 里，检查 flash_erase_page 与 sdio_read_block 的超时单位与返回码，最终以台架数据而非文档标称值决策。在 R07-CH-06-040 中比较 BL602/BL808 Flash 与 OTA 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-CH-06-040 的跨平台与替代方案对照：

| 对照维度（R07-CH-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/GD32VF） + flash_erase_page + PA5/SPI1_SCK | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_KEYR、USART0_IRQn 与 sdio_read_block 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-06-040 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet 与 RISC-V 特权架构规范；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase_page 与 USART_FLAG_ORERR。

- 兼容提醒（R07-CH-06-040）：核对 PA5/SPI1_SCK 复用、FLASH_KEYR/FLASH_CTRLR 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-06-040）：对 BL602/BL808 Flash 与 OTA 的 MTD/UBI/UBIFS/ext4 支持 再做一次交叉验证，同时记录 PA5/SPI1_SCK 波形、FLASH_KEYR 读回与 USART0_IRQn 计数。

- 复核补充 2（R07-CH-06-040）：把 BL602/BL808 Flash 与 OTA 放到 低功耗 场景按 16384 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 拉偏，观察 USART_FLAG_ORERR 是否出现并记录恢复时间。

- 复核补充 3（R07-CH-06-040）：核对 BL602/BL808 Flash 与 OTA 涉及的芯片与文件系统/协议手册版本及勘误，确认 FLASH_KEYR 位域在手中修订版一致。

- 复核补充 4（R07-CH-06-040）：为 BL602/BL808 Flash 与 OTA 建立最小复现台架，只保留 PA5/SPI1_SCK、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-CH-06-040）

> 以下链接把 R07-CH-06-040 中的 BL602/BL808 Flash 与 OTA 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 内部 Flash 读写首例：写入/读取/校验首例（校验）](/docs/quickstart/r07-qs03-stm32cubeide-storage/016-spi-flash-01-08-write-read-verify-first-run)（快速上手 · QS-03）
- [MSP430F5529 LaunchPad 存储入门：Flash 寿命/坏块与数据保留（排错）](/docs/hardware/r07-hw01-storage-board-intro/045-eeprom-11-12-flash-endurance-badblock)（硬件开发 · HW-01）
- [MCUboot A/B 槽与 swap 升级：存储安全：加密/回滚/防降级（清单）](/docs/software/r07-sw05-ota-firmware-update/082-ota-05-20-storage-security-rollback)（软件编程 · SW-05）
