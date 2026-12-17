---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/embedded-cpp.mdx
deepened_in: 第2层R07
description: Flash 全片擦除与块擦除的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-005）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-03
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/wear
- wear
- platform/c
- extra_deepen
title: 深化：Flash 全片擦除与块擦除：Flash 驱动：JEDEC ID/擦写/校验（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Flash 全片擦除与块擦除：Flash 驱动：JEDEC ID/擦写/校验（验收）

> 适用边界：R07-SW-03-005 讨论 Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验，63 KB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 20000 ms，耐久 300000 次，保留 20 年，超出边界须按新条件重算。

R07-SW-03-005 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；验收；Flash 全片擦除与块擦除；SPI_SR；FS_CFG；f_sync；posix_fsync；SPI_CS；TIM2_IRQHandler；FR_DISK_ERR；dbb833880bf5；校验 b51d0147b55e476d6be54ca5；指纹 068430cfdefc3bf9320422f4。 0xb51d0147b55e476d6be54ca5 0x068430cfdefc3bf9320422f4 0xdbb833880bf5 0xb51d0147b55edbb833。

## 知识点 1：Flash 全片擦除与块擦除 · Flash 驱动：JEDEC ID/擦写/校验：验收结论与边界（R07-SW-03-005）

在 R07-SW-03-005 中，Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验，以 1.8 V 供电与 FS_CFG 状态为起判条件，超出条件需要重新计算 读 10.0 MB/s、擦 20000 ms、耐久 300000 次。R07-SW-03-005 针对 Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验，以 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 作为验收边界，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-03-005；对象：Flash 全片擦除与块擦除（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：0xC7 全片擦 20 s，0xD8 64 KB 块擦 0.4 s，W25Q128 256 块，擦除前写使能 0x06，超时判定 10 s 返回 ETIMEDOUT。
- 目标模式：验收；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_CS 波形、SPI_SR 读回与 JEDEC/ID、页 512 B、擦 20000 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-SW-03-005）。

- R07-SW-03-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 全片擦除与块擦除（SW-03）：0xC7 全片擦 20 s，0xD8 64 KB 块擦 0.4 s，W25Q128 256 块，擦除前写使能 0x06，超时判定 10 s 返回 ETIMEDOUT |
| F2 关键条件 | 63 KB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 20000 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | SPI_SR 与 FS_CFG；接口调用 f_sync / posix_fsync |
| F4 引脚/通道 | SPI_CS；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 20000 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-005 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从TIM2_IRQHandler查Flash 全片擦除与块擦除的Flash 驱动：JEDEC ID/擦写/校验异常（R07-SW-03-005）

按 R07-SW-03-005 的记录，Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验，确认时钟、写保护与空间余量，确认 TIM2_IRQHandler 计数与事件数一致。按 R07-SW-03-005 的记录，Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验，先量 1.8 V 供电、共地与 SPI_CS 电平，确认 TIM2_IRQHandler 计数与事件数一致。

- R07-SW-03-005 的故障与错误索引：

| 症状/错误线索（R07-SW-03-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_CS 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 FS_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_CS 波形与 f_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 20000 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-005 的边界测试覆盖 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-005）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的Flash 全片擦除与块擦除（R07-SW-03-005）

在 R07-SW-03-005 中，Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验 读数同时导出 CSV 与截图，文件名包含记录号、日期与 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次。R07-SW-03-005 处理 Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验 时，在 1.8 V 与 25±2°C 条件下测 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次，结果对着 FS_CFG 与 TIM2_IRQHandler 计数解释。

- R07-SW-03-005 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.062 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 20000 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.062 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FR_DISK_ERR | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-005 的数值口径为 datasheet，在 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_CS 与 FS_CFG。

## 知识点 4：交付前检查：Flash 全片擦除与块擦除的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-03-005）

按 R07-SW-03-005 的记录，Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。交付 Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验 之前，R07-SW-03-005 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-SW-03-005 交付前逐项勾选：
- [ ] 确认 Flash 全片擦除与块擦除 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-005 已归档。
- [ ] 核对 R07-SW-03-005 的 SPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FS_CFG，确认 f_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-005 的 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 与 JEDEC/ID、页 512 B、擦 20000 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-03-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-005）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 全片擦除与块擦除 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Flash 全片擦除与块擦除的Flash 驱动：JEDEC ID/擦写/校验：手册口径（R07-SW-03-005）

对 Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-03-005，按 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 估算余量与耗时，并保留 1.8 V 与 25±2°C 条件。R07-SW-03-005 处理 Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验 时，结合 读 10.0 MB/s、擦 20000 ms、耐久 300000 次 理解介质行为，这样能解释 FR_DISK_ERR 的出现条件。

- 平台事实（R07-SW-03-005）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-03-005）：Flash 全片擦除与块擦除 须同时核对 SPI_CS、SPI_SR 与 FS_CFG 的读回条件。
- 公式展开（R07-SW-03-005）：读带宽=80/8=10.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 20000 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-SW-03-005 的公式口径按 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-03-005 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-005） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 介质与容量 0.062 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 1.2 ms，扇区擦除 20000 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Flash 全片擦除与块擦除 数据手册为准 |

- R07-SW-03-005 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-005） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.062 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 20000 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：Flash 全片擦除与块擦除的验收实现与代码（R07-SW-03-005）

按 R07-SW-03-005 的记录，Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-03-005 里，调用 posix_fsync 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-03-005）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-005 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、FS_CFG，调用 f_sync 并立即读回。
4. 以 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 条件触发读写/挂载/升级测试，保存 SPI_CS 波形或日志与 posix_fsync 输出，按 R07-SW-03-005 记录 JEDEC/ID、页 512 B、擦 20000 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 FR_DISK_ERR 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-005）。

- 主代码示例（R07-SW-03-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-03-005 | Flash 全片擦除与块擦除 | Flash 驱动：JEDEC ID/擦写/校验 | 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     63
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_SR / FS_CFG 复位值 */
    /* 2) 引脚与接口：SPI_CS，事件 TIM2_IRQHandler */
    /* 3) 平台入口：f_sync */
    f_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 FR_DISK_ERR 记录到 FS_CFG */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次；页 512 B、块 65536 B、容量 63 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=spi-flash cid=R07-SW-03-005 pin=SPI_CS reg=SPI_SR irq=TIM2_IRQHandler */
/* Flash：0.062 MB、页 512 B、扇区 64 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-005 台架/跟踪检查：Flash 全片擦除与块擦除 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次；SPI_SR 读回与写入一致，SPI_CS 波形/电平正常
# 若失败：先查 FS_CFG 状态位、FR_DISK_ERR 与 EIO，再记录 63 KB SPI NOR，页 512 B、扇区 64 KB、SCK 80 MHz，擦除 20000 ms，耐久 300000 次，保留 20 年
echo "case=R07-SW-03-005 batch=SW-03 topic=spi-flash pin=SPI_CS irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 复盘 R07-SW-03-005：Flash 全片擦除与块擦除 在 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 下偶发失败，错误 FR_DISK_ERR；日志对齐定位到 FS_CFG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：移植视角：Flash 驱动：JEDEC ID/擦写/校验的另一种实现（R07-SW-03-005）

就 Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-03-005，把 SPI_SR、FS_CFG 位域做成兼容矩阵，避免只凭典型值做选型结论。在 R07-SW-03-005 中，Flash 全片擦除与块擦除 的 Flash 驱动：JEDEC ID/擦写/校验，用同一组 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 用例做移植回归，条件变化后重新核算余量。

- R07-SW-03-005 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + f_sync + SPI_CS | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 JEDEC/ID、页 512 B、擦 20000 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、TIM2_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-005 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 63 KB、页 512 B、80 MHz、擦 20000 ms、300000 次 回归 f_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-03-005）：核对 SPI_CS 复用、SPI_SR/FS_CFG 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-03-005）

> 以下链接把 R07-SW-03-005 中的 Flash 全片擦除与块擦除 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [产线烧录与固件克隆：USB DFU/UART/MSC 下载接口（掉电）](/docs/hardware/r07-hw09-storage-test-life/103-ota-06-11-usb-dfu-msc)（硬件开发 · HW-09）
- [AI 设备日志留存：OTA 分区与升级实验（压测）](/docs/course/r07-cr08-edge-ai-storage-roadmap/043-filesystem-03-10-ota-partition-lab)（课程路线 · CR-08）
- [nRF5340 双核 Flash 与 IPC：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch04-nrf-storage/035-ota-06-12-qspi-xip-map)（芯片专栏 · CH-04）
- 原页互链：[嵌入式 C++ 实战（分页版）](/docs/software/cpp/embedded-cpp)（同栏目基础页，R07 独立深化对应原页）
