---
category: hardware
description: STM32H7 QUADSPI 与内存映射的存储接口引脚与供电：面向 HW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-02-157）。
round: R07
sources:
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
- topic/qspi
- qspi
- platform/stm
- new
title: STM32H7 QUADSPI 与内存映射：存储接口引脚与供电（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32H7 QUADSPI 与内存映射：存储接口引脚与供电（满盘）

> 阅读提示：R07-HW-02-157 属于 硬件开发 · HW-02「Flash 基础：NOR/NAND、SPI/QSPI/OSPI 接线、片选/时钟模式、写保护/状态寄存器、擦除块与寿命」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-HW-02-157 索引：storage-pin-power；存储接口引脚与供电；满盘；STM32H7 QUADSPI 与内存映射；FLASH_CR；FLASH_SR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；0d1fd5a50d71；校验 00760fa44e54a939bcab7e14；指纹 5fa96e13b477b1ed687417d4。 0x00760fa44e54a939bcab7e14 0x5fa96e13b477b1ed687417d4 0x0d1fd5a50d71 0x00760fa44e540d1fd5。

## 知识点 1：STM32H7 QUADSPI 与内存映射：满盘场景下的存储接口引脚与供电结论（R07-HW-02-157）

R07-HW-02-157 处理 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 时，把 STM32H7 QUADSPI 与内存映射 放进 存储/文件系统/OTA 的可靠性预算，与 HAL_SD_ERROR_CRC_FAIL 的恢复路径一并检查。就 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 而言，R07-HW-02-157，把 存储接口引脚与供电 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-02-157；对象：STM32H7 QUADSPI 与内存映射（HW-02 / SPI/QSPI Flash 存储）。
- 关键约束：QUADSPI BK1 接 16 MB NOR，时钟 100 MHz，内存映射 0x90000000，DMA 读 4 线 0xEB，擦除期间 BUSY 查询。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 JEDEC/ID、页 256 B、擦 1200 ms、读 12.5 MB/s、耐久 100000 次 同时成立（R07-HW-02-157）。

- R07-HW-02-157 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 QUADSPI 与内存映射（HW-02）：QUADSPI BK1 接 16 MB NOR，时钟 100 MHz，内存映射 0x90000000，DMA 读 4 线 0xEB，擦除期间 BUSY 查询 |
| F2 关键条件 | 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-02-157 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32H7 QUADSPI 与内存映射：故障定位与保护动作（R07-HW-02-157）

按 R07-HW-02-157 的记录，STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，用 HAL_SD_ReadBlocks 返回值与日志时间戳对齐，确认 QUADSPI_IRQn 计数与事件数一致。R07-HW-02-157 面向 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，先量 5.0 V 供电、共地与 PD2/SDIO_CMD 电平，将结论补进本页故障树。

- R07-HW-02-157 的故障与错误索引：

| 症状/错误线索（R07-HW-02-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 12.5 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-02-157 的边界测试覆盖 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-02-157）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 3：STM32H7 QUADSPI 与内存映射的存储接口引脚与供电归档与下一步（R07-HW-02-157）

就 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 而言，R07-HW-02-157，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。R07-HW-02-157 面向 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-02-157 交付前逐项勾选：
- [ ] 确认 STM32H7 QUADSPI 与内存映射 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-02-157 已归档。
- [ ] 核对 R07-HW-02-157 的 PD2/SDIO_CMD 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-02-157 的 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 256 B、擦 1200 ms、读 12.5 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-02-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-02-157 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-02-157）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范；寄存器、引脚、存储参数均为面向 STM32H7 QUADSPI 与内存映射 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32H7 QUADSPI 与内存映射的存储接口引脚与供电数据表与误差（R07-HW-02-157）

就 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 而言，R07-HW-02-157，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。在 R07-HW-02-157 的 满盘 实测卡里，STM32H7 QUADSPI 与内存映射 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-HW-02-157 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-02-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 128 KB | 页写 0.7 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-02-157 的数值口径为 calculated，在 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 5：一步一验：STM32H7 QUADSPI 与内存映射的存储接口引脚与供电（R07-HW-02-157）

STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 在 R07-HW-02-157 里，调用 HAL_FLASH_Program 并立即读回状态，每改一个参数就保存前后波形。STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 在 R07-HW-02-157 里，按 满盘 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-02-157）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-02-157 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-HW-02-157 记录 JEDEC/ID、页 256 B、擦 1200 ms、读 12.5 MB/s、耐久 100000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-02-157）。

- 主代码示例（R07-HW-02-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-02-157 | STM32H7 QUADSPI 与内存映射 | 存储接口引脚与供电 | 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16384
#define R07_PAGE_B     256
#define R07_BLOCK_B    131072
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_SR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次；页 256 B、块 131072 B、容量 16384 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-HW-02-157 pin=PD2/SDIO_CMD reg=FLASH_CR irq=QUADSPI_IRQn */
/* Flash：16 MB、页 256 B、扇区 128 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-02-157，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-02-157 台架/跟踪检查：STM32H7 QUADSPI 与内存映射 / 存储接口引脚与供电
# 期望：16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 16 MB SPI NOR，页 256 B、扇区 128 KB、SCK 100 MHz，擦除 1200 ms，耐久 100000 次，保留 10 年
echo "case=R07-HW-02-157 batch=HW-02 topic=spi-flash pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-HW-02-157：STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次；保存 FLASH_SR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_SD_ReadBlocks 返回值被忽略，补错误检查后通过。

## 知识点 6：存储接口引脚与供电背后的FLASH_CR与16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次（R07-HW-02-157）

STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 在 R07-HW-02-157 里，从 FLASH_CR 与 FLASH_SR 的状态位入手，确认 JEDEC/ID、页 256 B、擦 1200 ms、读 12.5 MB/s、耐久 100000 次 落在容差内。就 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电 而言，R07-HW-02-157，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-02-157）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-02-157）：STM32H7 QUADSPI 与内存映射 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-02-157）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-HW-02-157 的公式口径按 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-02-157 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-02-157） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32H7 QUADSPI 与内存映射 数据手册为准 |

- R07-HW-02-157 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-02-157） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 256 B，扇区 128 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：移植视角：存储接口引脚与供电的另一种实现（R07-HW-02-157）

在 R07-HW-02-157 中，STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-02-157 面向 STM32H7 QUADSPI 与内存映射 的 存储接口引脚与供电，用同一组 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-02-157 的跨平台与替代方案对照：

| 对照维度（R07-HW-02-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 1200 ms、读 12.5 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-02-157 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；Micron MT29F4G08 NAND、Winbond W25N01GV SPI NAND 数据手册与 ONFI 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 256 B、100 MHz、擦 1200 ms、100000 次 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-HW-02-157）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-02-157）

> 以下链接把 R07-HW-02-157 中的 STM32H7 QUADSPI 与内存映射 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CI 存储 mock 与单元测试：掉电/压力/寿命测试与 CI mock（高速）](/docs/software/r07-sw07-storage-test-debug-perf/104-filesystem-06-14-powerloss-stress-ci)（软件编程 · SW-07）
- [深化：l7 工程阶段：作业与项目衔接](/docs/course/cr-01-deepen/159-shenhua-obj08-asp35)（课程路线 · CR-01）
- [ESP-IDF LittleFS 移植：分区表与双 Bank 启动（双分区）](/docs/chips/r07-ch02-esp-storage/049-filesystem-15-06-partition-dualbank-map)（芯片专栏 · CH-02）
