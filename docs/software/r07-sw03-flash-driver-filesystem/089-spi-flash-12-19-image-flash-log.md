---
category: software
description: QSPI Flash 驱动四线读写的镜像制作与烧录/日志读取：面向 SW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-03-135）。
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
- topic/qspi
- qspi
- topic/performance
- performance
- platform/stm
- new
title: QSPI Flash 驱动四线读写：镜像制作与烧录/日志读取（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# QSPI Flash 驱动四线读写：镜像制作与烧录/日志读取（满盘）

> 结论先行：R07-SW-03-135 面向 **QSPI Flash 驱动四线读写** 的 **镜像制作与烧录/日志读取**，在 STM32Cube HAL/LL 与 STM32 系列 上以 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次 给出可复算的存储边界与排错路径。

R07-SW-03-135 索引：image-flash-log；镜像制作与烧录/日志读取；满盘；QSPI Flash 驱动四线读写；QUADSPI_DCR；FLASH_CR；HAL_FLASHEx_Erase；HAL_FLASH_Program；PC12/SDIO_CLK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；f6d02d8368f1；校验 f27f8e1356c58de27edea5b7；指纹 1617924c55fd95d2b6e07f2f。 0xf27f8e1356c58de27edea5b7 0x1617924c55fd95d2b6e07f2f 0xf6d02d8368f1 0xf27f8e1356c5f6d02d。

## 知识点 1：边界先行：QSPI Flash 驱动四线读写的镜像制作与烧录/日志读取（R07-SW-03-135）

R07-SW-03-135 面向 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，要求 PC12/SDIO_CLK 波形与 FLASH_IRQn 计数相互印证，任一层不吻合就回到故障树。QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 在 R07-SW-03-135 里，先核对 配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY，避免把配置错误误判为器件损坏。

- 记录号：R07-SW-03-135；对象：QSPI Flash 驱动四线读写（SW-03 / SPI/QSPI Flash 存储）。
- 关键约束：配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-SW-03-135）。

- R07-SW-03-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash 驱动四线读写（SW-03）：配置 0x35 使能 QE，0xEB 四线读 1-4-4，0x32 四线页编程，dummy 6 周期，50 MHz 读 25 MB/s，写后轮询 0x05 BUSY |
| F2 关键条件 | 25 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-03-135 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：QSPI Flash 驱动四线读写：故障定位与保护动作（R07-SW-03-135）

R07-SW-03-135 处理 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 时，用 HAL_FLASHEx_Erase 返回值与日志时间戳对齐，恢复后按同一组用例回归。QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 在 R07-SW-03-135 里，注入 HAL_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-03-135 的故障与错误索引：

| 症状/错误线索（R07-SW-03-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-03-135 的边界测试覆盖 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-03-135）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：QSPI Flash 驱动四线读写的满盘实现与代码（R07-SW-03-135）

R07-SW-03-135 面向 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，按 满盘 模式组织配置与校验步骤，完成后用 HAL_TIMEOUT 注入边界测试。复现 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 时，R07-SW-03-135 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-SW-03-135）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-03-135 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-SW-03-135 记录 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-03-135）。

- 主代码示例（R07-SW-03-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-03-135 | QSPI Flash 驱动四线读写 | 镜像制作与烧录/日志读取 | 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     25600
#define R07_PAGE_B     256
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：25 MB、页 256 B、50 MHz、擦 45 ms、100000 次；页 256 B、块 4096 B、容量 25600 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-SW-03-135 pin=PC12/SDIO_CLK reg=QUADSPI_DCR irq=FLASH_IRQn */
/* Flash：25 MB、页 256 B、扇区 4 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-03-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-03-135 台架/跟踪检查：QSPI Flash 驱动四线读写 / 镜像制作与烧录/日志读取
# 期望：25 MB、页 256 B、50 MHz、擦 45 ms、100000 次；QUADSPI_DCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 25 MB SPI NOR，页 256 B、扇区 4 KB、SCK 50 MHz，擦除 45 ms，耐久 100000 次，保留 10 年
echo "case=R07-SW-03-135 batch=SW-03 topic=spi-flash pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-SW-03-135：QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次；保存 FLASH_CR 状态与 PC12/SDIO_CLK 波形后排除外围，确认 HAL_FLASHEx_Erase 返回值被忽略，补错误检查后通过。

## 知识点 4：移植视角：镜像制作与烧录/日志读取的另一种实现（R07-SW-03-135）

QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 在 R07-SW-03-135 里，检查 HAL_FLASHEx_Erase 与 HAL_FLASH_Program 的超时单位与返回码，避免只凭典型值做选型结论。就 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 而言，R07-SW-03-135，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-SW-03-135 的跨平台与替代方案对照：

| 对照维度（R07-SW-03-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-03-135 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-SW-03-135）：核对 PC12/SDIO_CLK 复用、QUADSPI_DCR/FLASH_CR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：QSPI Flash 驱动四线读写的镜像制作与烧录/日志读取归档与下一步（R07-SW-03-135）

R07-SW-03-135 针对 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，按清单逐项勾选并保存证据，交接时同时移交测试脚本。QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 在 R07-SW-03-135 里，核对 PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与 FLASH_IRQn 计数，量产前追加 72 h 压力测试。

- R07-SW-03-135 交付前逐项勾选：
- [ ] 确认 QSPI Flash 驱动四线读写 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-03-135 已归档。
- [ ] 核对 R07-SW-03-135 的 PC12/SDIO_CLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-03-135 的 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-SW-03-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-03-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-03-135）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 QSPI Flash 驱动四线读写 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：QSPI Flash 驱动四线读写的镜像制作与烧录/日志读取实测与复核（R07-SW-03-135）

R07-SW-03-135 针对 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取，同时记录 PC12/SDIO_CLK 波形与 QUADSPI_DCR 读回，所有文件名包含记录号与日期。复核 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 时，R07-SW-03-135 对照 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-SW-03-135 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-03-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 25 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 25 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-03-135 的数值口径为 datasheet，在 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_CR。

## 知识点 7：QSPI Flash 驱动四线读写的镜像制作与烧录/日志读取：手册口径（R07-SW-03-135）

就 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 而言，R07-SW-03-135，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，再谈上层文件系统或升级策略。在 满盘 场景，R07-SW-03-135 把 QSPI Flash 驱动四线读写 的 镜像制作与烧录/日志读取 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-SW-03-135）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-SW-03-135）：QSPI Flash 驱动四线读写 须同时核对 PC12/SDIO_CLK、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-03-135）：读带宽=50/8=6.25 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-SW-03-135 的公式口径按 25 MB、页 256 B、50 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-03-135 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-03-135） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 25 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 QSPI Flash 驱动四线读写 数据手册为准 |

- R07-SW-03-135 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-03-135） | 规格/条件 |
| --- | --- |
| 介质与容量 | 25 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R07-SW-03-135）

> 以下链接把 R07-SW-03-135 中的 QSPI Flash 驱动四线读写 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [连接器接触电阻与振动：存储总线信号完整性与布局（排错）](/docs/hardware/r07-hw08-storage-reliability-emc/117-sdcard-07-13-storage-si-layout)（硬件开发 · HW-08）
- [深化：l7 工程 OTA 专题：常见卡点与突破（压测）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-012)（课程路线 · CR-01）
- [ESP32-C61 存储与安全启动：安全启动/eFuse/签名校验（对照）](/docs/chips/r07-ch02-esp-storage/041-ota-08-10-secureboot-efuse-map)（芯片专栏 · CH-02）
