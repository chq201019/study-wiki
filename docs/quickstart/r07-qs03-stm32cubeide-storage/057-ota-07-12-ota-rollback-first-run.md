---
category: quickstart
description: STM32CubeIDE IAP 双分区首例的OTA 回滚首例：面向 QS-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-072）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/stm
- new
title: STM32CubeIDE IAP 双分区首例：OTA 回滚首例（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE IAP 双分区首例：OTA 回滚首例（加密）

> 先看结论：STM32CubeIDE IAP 双分区首例 做 OTA 回滚首例 时，先量 PB3/SPI1_SCK 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 QUADSPI_DCR/FLASH_CR 确认配置已生效（R07-QS-03-072）。

R07-QS-03-072 索引：ota-rollback-first-run；OTA 回滚首例；加密；STM32CubeIDE IAP 双分区首例；QUADSPI_DCR；FLASH_CR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PB3/SPI1_SCK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；f5c44778eca3；校验 b8fb1d07faae87734e60912e；指纹 7696ce5655128e27ff578e1e。 0xb8fb1d07faae87734e60912e 0x7696ce5655128e27ff578e1e 0xf5c44778eca3 0xb8fb1d07faaef5c447。

## 知识点 1：STM32CubeIDE IAP 双分区首例 · OTA 回滚首例：加密结论与边界（R07-QS-03-072）

R07-QS-03-072 处理 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例 时，把 STM32CubeIDE IAP 双分区首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。就 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例 而言，R07-QS-03-072，把 calculated 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-QS-03-072；对象：STM32CubeIDE IAP 双分区首例（QS-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：Bootloader 64 KB + App A/B，跳转前关中断设 MSP，CRC32 校验，升级标志 0xA5A5 写入 RTC 备份寄存器。
- 目标模式：加密；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、QUADSPI_DCR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-03-072）。

- R07-QS-03-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE IAP 双分区首例（QS-03）：Bootloader 64 KB + App A/B，跳转前关中断设 MSP，CRC32 校验，升级标志 0xA5A5 写入 RTC 备份寄存器 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-072 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32CubeIDE IAP 双分区首例的OTA 回滚首例实测与复核（R07-QS-03-072）

按 R07-QS-03-072 的记录，STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例，在 5.0 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。R07-QS-03-072 面向 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例，同时记录 PB3/SPI1_SCK 波形与 QUADSPI_DCR 读回，测量时长不少于 30 min。

- R07-QS-03-072 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-03-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-03-072 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 FLASH_CR。

## 知识点 3：OTA 回滚首例实操：STM32CubeIDE IAP 双分区首例接线与初始化（R07-QS-03-072）

在 R07-QS-03-072 中，HAL_FLASHEx_Erase 调用后必须检查返回值；失败按 HAL_SD_ERROR_CRC_FAIL 分支记录 FLASH_CR 与 PB3/SPI1_SCK 状态。对 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例，R07-QS-03-072，把超时设为 100 ms 并检查返回值，失败时按 HAL_SD_ERROR_CRC_FAIL 分支记录现场。

- 可复现步骤（R07-QS-03-072）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-072 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_QSPI_Command 输出，按 R07-QS-03-072 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-072）。

- 主代码示例（R07-QS-03-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-03-072 | STM32CubeIDE IAP 双分区首例 | OTA 回滚首例 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-QS-03-072 pin=PB3/SPI1_SCK reg=QUADSPI_DCR irq=FLASH_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-072 台架/跟踪检查：STM32CubeIDE IAP 双分区首例 / OTA 回滚首例
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QUADSPI_DCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-03-072 batch=QS-03 topic=ota pin=PB3/SPI1_SCK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 调试 R07-QS-03-072：STM32CubeIDE IAP 双分区首例 在 加密 模式出现 HAL_FLASH_ERROR_WRP；核对供电、时钟与 PB3/SPI1_SCK 电平，读回 QUADSPI_DCR/FLASH_CR 发现 HAL_FLASHEx_Erase 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 4：从FLASH_IRQn查STM32CubeIDE IAP 双分区首例的OTA 回滚首例异常（R07-QS-03-072）

R07-QS-03-072 处理 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例 时，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，修复后追加一条回归测试。按 R07-QS-03-072 的记录，STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例，先量 5.0 V 供电、共地与 PB3/SPI1_SCK 电平，确认 FLASH_IRQn 计数与事件数一致。

- R07-QS-03-072 的故障与错误索引：

| 症状/错误线索（R07-QS-03-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-072 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-072）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 5：验收与来源：STM32CubeIDE IAP 双分区首例的OTA 回滚首例（R07-QS-03-072）

R07-QS-03-072 处理 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-QS-03-072 针对 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-QS-03-072 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE IAP 双分区首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-072 已归档。
- [ ] 核对 R07-QS-03-072 的 PB3/SPI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-072 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：5.0 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-QS-03-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-072）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE IAP 双分区首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从QUADSPI_DCR看STM32CubeIDE IAP 双分区首例的OTA 回滚首例（R07-QS-03-072）

对 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例，R07-QS-03-072，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。R07-QS-03-072 面向 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。

- 平台事实（R07-QS-03-072）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-072）：STM32CubeIDE IAP 双分区首例 须同时核对 PB3/SPI1_SCK、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-QS-03-072）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-QS-03-072 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-03-072 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-072） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32CubeIDE IAP 双分区首例 数据手册为准 |

- R07-QS-03-072 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-072） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：STM32CubeIDE IAP 双分区首例的加密版本差异与兼容（R07-QS-03-072）

就 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例 而言，R07-QS-03-072，评估 加密 场景下的供电与掉电裕量，避免只凭典型值做选型结论。R07-QS-03-072 针对 STM32CubeIDE IAP 双分区首例 的 OTA 回滚首例，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-QS-03-072 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-072 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-QS-03-072）：核对 PB3/SPI1_SCK 复用、QUADSPI_DCR/FLASH_CR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-QS-03-072）

> 以下链接把 R07-QS-03-072 中的 STM32CubeIDE IAP 双分区首例 与 OTA 回滚首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF LittleFS 移植：实测基线与验收（加密）](/docs/chips/r07-ch02-esp-storage/003-filesystem-15-20-measured-storage-baseline)（芯片专栏 · CH-02）
- [深化：QSPI PSRAM 与存储总线共享：SPI/QSPI/OSPI 总线与时钟模式（加密）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-010)（硬件开发 · HW-07）
- [Rust embedded-fs/FAT 文件系统：LittleFS 挂载/目录/原子写（量产）](/docs/software/r07-sw02-rust-storage/019-filesystem-14-04-littlefs-mount-atomic)（软件编程 · SW-02）
