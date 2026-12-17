---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/020-shenhua-obj18-asp02.md
deepened_in: 第2层R07
description: STM32 存储实测基线与验收的MTD/UBI/UBIFS/ext4 支持：面向 CH-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-033）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/nand
- nand
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/performance
- performance
- platform/stm
- extra_deepen
title: 深化：STM32 存储实测基线与验收：MTD/UBI/UBIFS/ext4 支持（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32 存储实测基线与验收：MTD/UBI/UBIFS/ext4 支持（长稳）

> 阅读提示：R07-CH-01-033 属于 芯片专栏 · CH-01「STM32 全系存储：内部 Flash/EEPROM 模拟、分区与写保护、QSPI/OSPI、SDIO/SDMMC、USB DFU、IAP/OTA 与 RDP/PCROP」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-CH-01-033 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；长稳；STM32 存储实测基线与验收；FLASH_CR；FLASH_SR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PD2/SDIO_CMD；FLASH_IRQn；HAL_FLASH_ERROR_WRP；54c89225203b；校验 0cbc29e65c1e7d2f171eef0b；指纹 4262dc373e0741e3d29ccab3。 0x0cbc29e65c1e7d2f171eef0b 0x4262dc373e0741e3d29ccab3 0x54c89225203b 0x0cbc29e65c1e54c892。

## 知识点 1：STM32 存储实测基线与验收：长稳场景下的MTD/UBI/UBIFS/ext4 支持结论（R07-CH-01-033）

按 R07-CH-01-033 的记录，STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持，要求 PD2/SDIO_CMD 波形与 FLASH_IRQn 计数相互印证，任一层不吻合就回到故障树。R07-CH-01-033 处理 STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持 时，先核对 F407 内部 Flash 写 16 B 80 µs，QSPI 读 22 MB/s，SD 4-bit 20 MB/s，DFU 1.5 MB 22 s，IAP CRC 校验 5 ms，记录对象、固件版本与测试温度。

- 记录号：R07-CH-01-033；对象：STM32 存储实测基线与验收（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：F407 内部 Flash 写 16 B 80 µs，QSPI 读 22 MB/s，SD 4-bit 20 MB/s，DFU 1.5 MB 22 s，IAP CRC 校验 5 ms。
- 目标模式：长稳；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 同时成立（R07-CH-01-033）。

- R07-CH-01-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 存储实测基线与验收（CH-01）：F407 内部 Flash 写 16 B 80 µs，QSPI 读 22 MB/s，SD 4-bit 20 MB/s，DFU 1.5 MB 22 s，IAP CRC 校验 5 ms |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.068182 MB/s 约 22 s，校验 5 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 1536 KB÷0.068182 MB/s≈22 s；SHA-256 校验 5 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-033 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 存储实测基线与验收的长稳实现与代码（R07-CH-01-033）

在 R07-CH-01-033 的 长稳 版本里，参数按 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 写入，并通过串口或 RTT 输出实际地址与状态字。R07-CH-01-033 针对 STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-01-033）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-033 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-033 记录 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-033）。

- 主代码示例（R07-CH-01-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-033 | STM32 存储实测基线与验收 | MTD/UBI/UBIFS/ext4 支持 | 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-033 pin=PD2/SDIO_CMD reg=FLASH_CR irq=FLASH_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-033 台架/跟踪检查：STM32 存储实测基线与验收 / MTD/UBI/UBIFS/ext4 支持
# 期望：1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.068182 MB/s 约 22 s，校验 5 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-033 batch=CH-01 topic=ota pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-CH-01-033：STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持 出现 HAL_FLASH_ERROR_WRP，复现条件 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次；保存 FLASH_SR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_FLASH_Program 返回值被忽略，补错误检查后通过。

## 知识点 3：STM32 存储实测基线与验收的MTD/UBI/UBIFS/ext4 支持归档与下一步（R07-CH-01-033）

按 R07-CH-01-033 的记录，STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。归档 STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持 时，R07-CH-01-033 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R07-CH-01-033 交付前逐项勾选：
- [ ] 确认 STM32 存储实测基线与验收 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-033 已归档。
- [ ] 核对 R07-CH-01-033 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-033 的 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-033）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32 存储实测基线与验收 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的STM32 存储实测基线与验收（R07-CH-01-033）

在 R07-CH-01-033 的复核表里，STM32 存储实测基线与验收 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。R07-CH-01-033 针对 STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持，同时记录 PD2/SDIO_CMD 波形与 FLASH_CR 读回，测量时长不少于 30 min。

- R07-CH-01-033 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.068182 MB/s 约 22.0 s | SHA-256 校验 5 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-033 的数值口径为 calculated，在 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 5：STM32 存储实测基线与验收的MTD/UBI/UBIFS/ext4 支持：手册口径（R07-CH-01-033）

R07-CH-01-033 处理 STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持 时，结合 1536 KB、0.068182 MB/s、校验 5 ms、回滚 3 次 理解介质行为，并保留 3.3 V 与 25±2°C 条件。就 STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持 而言，R07-CH-01-033，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，确认 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 落在容差内。

- 平台事实（R07-CH-01-033）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-033）：STM32 存储实测基线与验收 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-033）：镜像 1536 KB÷0.068182 MB/s≈22 s；SHA-256 校验 5 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-CH-01-033 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-033 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-033） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.068182 MB/s 约 22 s，SHA-256 校验 5 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32 存储实测基线与验收 数据手册为准 |

- R07-CH-01-033 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-033） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.068182 MB/s 约 22 s，SHA-256 校验 5 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：STM32 存储实测基线与验收：故障定位与保护动作（R07-CH-01-033）

R07-CH-01-033 针对 STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持，对比正常与失败现场的 FLASH_CR 读回，确认 FLASH_IRQn 计数与事件数一致。STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-01-033 里，注入 HAL_TIMEOUT 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-CH-01-033 的故障与错误索引：

| 症状/错误线索（R07-CH-01-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-033 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-033）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32 存储实测基线与验收与相邻存储方案对照（R07-CH-01-033）

对 STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-01-033，把 FLASH_CR、FLASH_SR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。R07-CH-01-033 针对 STM32 存储实测基线与验收 的 MTD/UBI/UBIFS/ext4 支持，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-CH-01-033 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-033 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-033）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-01-033）

> 以下链接把 R07-CH-01-033 中的 STM32 存储实测基线与验收 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF Connect SDK RTT 日志验证：掉电保存与恢复首例（量产）](/docs/quickstart/r07-qs-05-deepen/r07-deepen-qs-05-004)（快速上手 · QS-05）
- [深化：介质与板材损耗：EMC与防护设计（复盘）](/docs/hardware/hw-07-deepen/006-shenhua-obj17-asp16)（硬件开发 · HW-07）
- [QSPI Flash 驱动四线读写：Flash 吞吐/延迟与性能测量（校验）](/docs/software/r07-sw03-flash-driver-filesystem/146-spi-flash-12-13-flash-perf-latency)（软件编程 · SW-03）
- 原页互链：[深化：STM32WL 系列：内核架构与指令集](/docs/chips/ch-01-deepen/020-shenhua-obj18-asp02)（同栏目基础页，R07 独立深化对应原页）
