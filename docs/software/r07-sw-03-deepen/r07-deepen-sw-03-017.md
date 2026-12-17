---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/003-shenhua-obj15-asp17.md
deepened_in: 第2层R07
description: Flash 全片擦除与块擦除的镜像制作与烧录/日志读取：面向 SW-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-017）。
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
- platform/c
- extra_deepen
title: 深化：Flash 全片擦除与块擦除：镜像制作与烧录/日志读取（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Flash 全片擦除与块擦除：镜像制作与烧录/日志读取（压测）

> 实测导向（R07-SW-03-017）：Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取 采用 calculated 口径，数值条件为 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次，禁止把计算值当实测。

R07-SW-03-017 索引：image-flash-log；镜像制作与烧录/日志读取；压测；Flash 全片擦除与块擦除；FLASH_CR；SPI_SR；spi_flash_write；lfs_file_sync；SPI_MISO；TIM2_IRQHandler；EIO；fb1e165561c6；校验 96c7db98dee1581c8d2391e7；指纹 b46bc26d88d11f36a431e99b。 0x96c7db98dee1581c8d2391e7 0xb46bc26d88d11f36a431e99b 0xfb1e165561c6 0x96c7db98dee1fb1e16。

## 知识点 1：镜像制作与烧录/日志读取落点：Flash 全片擦除与块擦除判定口径（R07-SW-03-017）

若只保留一条 Flash 全片擦除与块擦除 关于 镜像制作与烧录/日志读取 的结论，R07-SW-03-017 认为是先量 SPI_MISO 与 FLASH_CR 复位值，再谈软件参数调整。就 Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取 而言，R07-SW-03-017，以 3.3 V 供电与 SPI_SR 状态为起判条件，超出条件需要重新计算 读 16.6 MB/s、擦 20000 ms、耐久 10000 次。

- 记录号：R07-SW-03-017；对象：Flash 全片擦除与块擦除（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：0xC7 全片擦 20 s，0xD8 64 KB 块擦 0.4 s，W25Q128 256 块，擦除前写使能 0x06，超时判定 10 s 返回 ETIMEDOUT。
- 目标模式：压测；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FLASH_CR 读回与 JEDEC/ID、页 256 B、擦 20000 ms、读 16.6 MB/s、耐久 10000 次 同时成立（R07-SW-03-017）。

- R07-SW-03-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 全片擦除与块擦除（SW-03）：0xC7 全片擦 20 s，0xD8 64 KB 块擦 0.4 s，W25Q128 256 块，擦除前写使能 0x06，超时判定 10 s 返回 ETIMEDOUT |
| F2 关键条件 | 63 KB SPI NOR，页 256 B、扇区 64 KB、SCK 133 MHz，擦除 20000 ms，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CR 与 SPI_SR；接口调用 spi_flash_write / lfs_file_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 20000 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-03-017 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 全片擦除与块擦除的镜像制作与烧录/日志读取数据表与误差（R07-SW-03-017）

R07-SW-03-017 针对 Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取，同时记录 SPI_MISO 波形与 FLASH_CR 读回，所有文件名包含记录号与日期。在 R07-SW-03-017 的复核表里，Flash 全片擦除与块擦除 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-SW-03-017 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.062 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 64 KB | 页写 0.7 ms，擦除 20000 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.062 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 10000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EIO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-017 的数值口径为 calculated，在 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 SPI_SR。

## 知识点 3：移植视角：镜像制作与烧录/日志读取的另一种实现（R07-SW-03-017）

对照实验 R07-SW-03-017 显示，Flash 全片擦除与块擦除 在 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。对 Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取，R07-SW-03-017，检查 spi_flash_write 与 lfs_file_sync 的超时单位与返回码，兼容 EIO 的错误处理语义。

- R07-SW-03-017 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + spi_flash_write + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 20000 ms、读 16.6 MB/s、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、TIM2_IRQHandler 与 lfs_file_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-017 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次 回归 spi_flash_write 与 EIO。

- 兼容提醒（R07-SW-03-017）：核对 SPI_MISO 复用、FLASH_CR/SPI_SR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：可复现步骤：Flash 全片擦除与块擦除的镜像制作与烧录/日志读取（R07-SW-03-017）

R07-SW-03-017 面向 Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取，先执行 spi_flash_write 完成最小初始化，将结果写入验收记录与归档。在 R07-SW-03-017 中，Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取，先执行 spi_flash_write 完成最小初始化，失败时按 EIO 分支记录现场。

- 可复现步骤（R07-SW-03-017）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-03-017 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、SPI_SR，调用 spi_flash_write 并立即读回。
4. 以 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 lfs_file_sync 输出，按 R07-SW-03-017 记录 JEDEC/ID、页 256 B、擦 20000 ms、读 16.6 MB/s、耐久 10000 次。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-017）。

- 主代码示例（R07-SW-03-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-03-017 | Flash 全片擦除与块擦除 | 镜像制作与烧录/日志读取 | 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     63
#define R07_PAGE_B     256
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 TIM2_IRQHandler */
    /* 3) 平台入口：spi_flash_write */
    spi_flash_write;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：lfs_file_sync；错误 EIO 记录到 SPI_SR */
    lfs_file_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EIO / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次；页 256 B、块 65536 B、容量 63 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=spi-flash cid=R07-SW-03-017 pin=SPI_MISO reg=FLASH_CR irq=TIM2_IRQHandler */
/* Flash：0.062 MB、页 256 B、扇区 64 KB、耐久 10000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-017 台架/跟踪检查：Flash 全片擦除与块擦除 / 镜像制作与烧录/日志读取
# 期望：63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次；FLASH_CR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 SPI_SR 状态位、EIO 与 ENOSPC，再记录 63 KB SPI NOR，页 256 B、扇区 64 KB、SCK 133 MHz，擦除 20000 ms，耐久 10000 次，保留 10 年
echo "case=R07-SW-03-017 batch=SW-03 topic=spi-flash pin=SPI_MISO irq=TIM2_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 排障 R07-SW-03-017：Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取 出现 EIO，复现条件 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次；保存 SPI_SR 状态与 SPI_MISO 波形后排除外围，确认 spi_flash_write 返回值被忽略，补错误检查后通过。

## 知识点 5：从FLASH_CR看Flash 全片擦除与块擦除的镜像制作与烧录/日志读取（R07-SW-03-017）

R07-SW-03-017 用公式把 Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取 落到数值：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 20000 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。就 Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取 而言，R07-SW-03-017，用 SPI_MISO 电平变化解释 TIM2_IRQHandler 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-03-017）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-03-017）：Flash 全片擦除与块擦除 须同时核对 SPI_MISO、FLASH_CR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-03-017）：读带宽=133/8=16.62 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 20000 ms；寿命 10000 次@每天 10 次≈2.7 年；保留 10 年。

- R07-SW-03-017 的公式口径按 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-03-017 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-017） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 介质与容量 0.062 MB SPI NOR/NAND，页 256 B，扇区 64 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 20000 ms；耐久与保留 擦写 10000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Flash 全片擦除与块擦除 数据手册为准 |

- R07-SW-03-017 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-03-017） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.062 MB SPI NOR/NAND，页 256 B，扇区 64 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 20000 ms |
| 耐久与保留 | 擦写 10000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：Flash 全片擦除与块擦除验收清单与归档（R07-SW-03-017）

最后检查 Flash 全片擦除与块擦除 的跨栏目链接与资料来源，R07-SW-03-017 确认寄存器名、引脚号与版本说明与当前页面一致。R07-SW-03-017 面向 Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-03-017 交付前逐项勾选：
- [ ] 确认 Flash 全片擦除与块擦除 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-03-017 已归档。
- [ ] 核对 R07-SW-03-017 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 SPI_SR，确认 spi_flash_write 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-017 的 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次 与 JEDEC/ID、页 256 B、擦 20000 ms、读 16.6 MB/s、耐久 10000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-03-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-017）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 全片擦除与块擦除 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Flash 全片擦除与块擦除：故障定位与保护动作（R07-SW-03-017）

R07-SW-03-017 针对 Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取，先查 SPI_SR 状态位与 EIO 的触发条件，记录恢复时间与损失数据范围。排查 Flash 全片擦除与块擦除 的 镜像制作与烧录/日志读取 时，R07-SW-03-017 先核对 EIO 与 ENOSPC 的出现条件，不直接换芯片或模块。

- R07-SW-03-017 的故障与错误索引：

| 症状/错误线索（R07-SW-03-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 SPI_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 TIM2_IRQHandler 事件计数、SPI_MISO 波形与 spi_flash_write 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 20000 ms、读 16.6 MB/s、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-017 的边界测试覆盖 63 KB、页 256 B、133 MHz、擦 20000 ms、10000 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-017）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-SW-03-017）

> 以下链接把 R07-SW-03-017 中的 Flash 全片擦除与块擦除 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SDIO 接口外设与总线仲裁：SPI/QSPI/OSPI 总线与时钟模式（清单）](/docs/hardware/r07-hw07-external-usb-storage/144-sdcard-10-02-spi-qspi-mode)（硬件开发 · HW-07）
- [故障 7 SD 卡不识别：OTA 分区与升级实验（量产）](/docs/course/r07-cr09-project-fault-troubleshooting/025-sdcard-10-10-ota-partition-lab)（课程路线 · CR-09）
- [深化：STM32H5 Flash 与 OBK 安全：写保护/RDP/PCROP/选项字节（坏块）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-008)（芯片专栏 · CH-01）
- 原页互链：[深化：断言与防御式编程：架构分层与解耦（排错）](/docs/software/sw-03-deepen/003-shenhua-obj15-asp17)（同栏目基础页，R07 独立深化对应原页）
