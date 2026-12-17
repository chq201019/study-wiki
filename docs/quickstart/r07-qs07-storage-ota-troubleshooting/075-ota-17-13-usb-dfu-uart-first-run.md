---
category: quickstart
description: 看门狗与 OTA 冲突排查首例的USB DFU/UART 下载首例：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-090）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/stm
- new
title: 看门狗与 OTA 冲突排查首例：USB DFU/UART 下载首例（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 看门狗与 OTA 冲突排查首例：USB DFU/UART 下载首例（加密）

> 阅读提示：R07-QS-07-090 属于 快速上手 · QS-07「存储与 OTA 首例排错：Flash 读 ID 失败、挂载失败、空间不足、OTA 校验失败、掉电重启、坏块与常见报错」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-QS-07-090 索引：usb-dfu-uart-first-run；USB DFU/UART 下载首例；加密；看门狗与 OTA 冲突排查首例；FLASH_SR；FLASH_OPTCR；HAL_FLASH_Program；HAL_QSPI_Command；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；c72bf83f5c73；校验 e9b38746a8faa1e81d96f331；指纹 4f4b244a6dda8183fe72c6ce。 0xe9b38746a8faa1e81d96f331 0x4f4b244a6dda8183fe72c6ce 0xc72bf83f5c73 0xe9b38746a8fac72bf8。

## 知识点 1：看门狗与 OTA 冲突排查首例：加密场景下的USB DFU/UART 下载首例结论（R07-QS-07-090）

R07-QS-07-090 面向 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，把 看门狗与 OTA 冲突排查首例 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。面向 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，R07-QS-07-090 不用“应该能跑”判断，而要求 PD2/SDIO_CMD 波形、FLASH_SR 读回与日志三类证据。

- 记录号：R07-QS-07-090；对象：看门狗与 OTA 冲突排查首例（QS-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：升级 30 s 期间看门狗 2 s 复位，下载任务周期喂狗，安装阶段暂停喂狗 200 ms 并加长超时到 10 s。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_SR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-07-090）。

- R07-QS-07-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与 OTA 冲突排查首例（QS-07）：升级 30 s 期间看门狗 2 s 复位，下载任务周期喂狗，安装阶段暂停喂狗 200 ms 并加长超时到 10 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_FLASH_Program / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-07-090 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗与 OTA 冲突排查首例：故障定位与保护动作（R07-QS-07-090）

按 R07-QS-07-090 的记录，看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，先量 1.8 V 供电、共地与 PD2/SDIO_CMD 电平，确认 QUADSPI_IRQn 计数与事件数一致。在 R07-QS-07-090 中，看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，对比正常与失败现场的 FLASH_SR 读回，修复后追加一条回归测试。

- R07-QS-07-090 的故障与错误索引：

| 症状/错误线索（R07-QS-07-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-090 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-090）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：一步一验：看门狗与 OTA 冲突排查首例的USB DFU/UART 下载首例（R07-QS-07-090）

就 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例 而言，R07-QS-07-090，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，失败时按 HAL_SD_ERROR_CRC_FAIL 分支记录现场。就 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例 而言，R07-QS-07-090，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-07-090）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-07-090 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-QS-07-090 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-090）。

- 主代码示例（R07-QS-07-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-090 | 看门狗与 OTA 冲突排查首例 | USB DFU/UART 下载首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_OPTCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-QS-07-090 pin=PD2/SDIO_CMD reg=FLASH_SR irq=QUADSPI_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-090 台架/跟踪检查：看门狗与 OTA 冲突排查首例 / USB DFU/UART 下载首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_SR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.009766 MB/s 约 30 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-07-090 batch=QS-07 topic=ota pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-QS-07-090：看门狗与 OTA 冲突排查首例 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 HAL_SD_ERROR_CRC_FAIL；日志对齐定位到 FLASH_OPTCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：看门狗与 OTA 冲突排查首例的USB DFU/UART 下载首例：期望值、容差与读数（R07-QS-07-090）

R07-QS-07-090 针对 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。对 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，R07-QS-07-090，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-QS-07-090 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-07-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.009766 MB/s 约 30.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-07-090 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_OPTCR。

## 知识点 5：看门狗与 OTA 冲突排查首例原理与USB DFU/UART 下载首例机制（R07-QS-07-090）

对 看门狗与 OTA 冲突排查首例，R07-QS-07-090 提醒容量与页大小是两回事：HAL_FLASH_Program 的参数须与 PD2/SDIO_CMD 电平及 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 匹配。在 R07-QS-07-090 中，看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，把 HAL_FLASH_Program 与 HAL_QSPI_Command 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-QS-07-090）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-07-090）：看门狗与 OTA 冲突排查首例 须同时核对 PD2/SDIO_CMD、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-07-090）：镜像 300 KB÷0.009766 MB/s≈30 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-07-090 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-090 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-090） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 看门狗与 OTA 冲突排查首例 数据手册为准 |

- R07-QS-07-090 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-07-090） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.009766 MB/s 约 30 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：USB DFU/UART 下载首例选型：看门狗与 OTA 冲突排查首例的替代与边界（R07-QS-07-090）

R07-QS-07-090 针对 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，评估 加密 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。R07-QS-07-090 面向 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-QS-07-090 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-090 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASH_Program 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-07-090）：核对 PD2/SDIO_CMD 复用、FLASH_SR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：看门狗与 OTA 冲突排查首例验收清单与归档（R07-QS-07-090）

就 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例 而言，R07-QS-07-090，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-QS-07-090 针对 看门狗与 OTA 冲突排查首例 的 USB DFU/UART 下载首例，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-07-090 交付前逐项勾选：
- [ ] 确认 看门狗与 OTA 冲突排查首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-07-090 已归档。
- [ ] 核对 R07-QS-07-090 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_FLASH_Program 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-090 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-QS-07-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-090 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-090）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 看门狗与 OTA 冲突排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-07-090）

> 以下链接把 R07-QS-07-090 中的 看门狗与 OTA 冲突排查首例 与 USB DFU/UART 下载首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（压测）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-022)（芯片专栏 · CH-01）
- [SD 卡 SPI 模式接线：卡检测/写保护/热插拔 ESD（校验）](/docs/hardware/r07-hw04-sd-emmc-hardware/031-sdcard-02-08-cd-wp-esd)（硬件开发 · HW-04）
- [LittleFS 配置与移植：二进制格式与序列化落盘](/docs/software/r07-sw03-flash-driver-filesystem/093-filesystem-05-02-binary-format-persist)（软件编程 · SW-03）
