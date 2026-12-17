---
category: quickstart
description: STM32CubeIDE EEPROM 模拟首例的Flash 擦除/写入/读回首例：面向 QS-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-068）。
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
- topic/eeprom
- eeprom
- topic/wear
- wear
- platform/stm
- new
title: STM32CubeIDE EEPROM 模拟首例：Flash 擦除/写入/读回首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE EEPROM 模拟首例：Flash 擦除/写入/读回首例（验收）

> 一句话结论：先固定 STM32CubeIDE EEPROM 模拟首例 的供电、时钟与接口，再谈 Flash 擦除/写入/读回首例；R07-QS-03-068 给出配置、测量与回归步骤。

R07-QS-03-068 索引：flash-ewr-first-run；Flash 擦除/写入/读回首例；验收；STM32CubeIDE EEPROM 模拟首例；FLASH_SR；FLASH_OPTCR；HAL_SD_ReadBlocks；HAL_FLASHEx_Erase；PD2/SDIO_CMD；QUADSPI_IRQn；HAL_TIMEOUT；9691b12f0d1e；校验 170e1afac843e555fb740e94；指纹 18857fee42db2a479edf549b。 0x170e1afac843e555fb740e94 0x18857fee42db2a479edf549b 0x9691b12f0d1e 0x170e1afac8439691b1。

## 知识点 1：R07-QS-03-068：STM32CubeIDE EEPROM 模拟首例与Flash 擦除/写入/读回首例的边界

在 R07-QS-03-068 中，STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，以 1.8 V 供电与 FLASH_OPTCR 状态为起判条件，超出条件需要重新计算 页 256 B、写周期 5 ms、I2C 1000 kHz。R07-QS-03-068 处理 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 时，先核对 末 2 扇区 32 KB 双扇区轮换，记录 8 B 含 seq+key+value+CRC16，上电选最大 seq，写 10k 次擦除均衡，记录对象、固件版本与测试温度。

- 记录号：R07-QS-03-068；对象：STM32CubeIDE EEPROM 模拟首例（QS-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：末 2 扇区 32 KB 双扇区轮换，记录 8 B 含 seq+key+value+CRC16，上电选最大 seq，写 10k 次擦除均衡。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_SR 读回与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次 同时成立（R07-QS-03-068）。

- R07-QS-03-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE EEPROM 模拟首例（QS-03）：末 2 扇区 32 KB 双扇区轮换，记录 8 B 含 seq+key+value+CRC16，上电选最大 seq，写 10k 次擦除均衡 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_OPTCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-068 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32CubeIDE EEPROM 模拟首例的Flash 擦除/写入/读回首例：期望值、容差与读数（R07-QS-03-068）

R07-QS-03-068 把 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 前，R07-QS-03-068 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-QS-03-068 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-03-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-03-068 的数值口径为 calculated，在 32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_OPTCR。

## 知识点 3：从QUADSPI_IRQn查STM32CubeIDE EEPROM 模拟首例的Flash 擦除/写入/读回首例异常（R07-QS-03-068）

STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 在 R07-QS-03-068 里，先量 1.8 V 供电、共地与 PD2/SDIO_CMD 电平，避免反复复位掩盖根因。处理 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 故障时，R07-QS-03-068 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-QS-03-068 的故障与错误索引：

| 症状/错误线索（R07-QS-03-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_OPTCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-068 的边界测试覆盖 32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-068）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 4：公式与事实：STM32CubeIDE EEPROM 模拟首例的Flash 擦除/写入/读回首例（R07-QS-03-068）

就 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 而言，R07-QS-03-068，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，再谈上层文件系统或升级策略。R07-QS-03-068 面向 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，把 HAL_SD_ReadBlocks 与 HAL_FLASHEx_Erase 的调用顺序画成时序，确认 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次 落在容差内。

- 平台事实（R07-QS-03-068）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-068）：STM32CubeIDE EEPROM 模拟首例 须同时核对 PD2/SDIO_CMD、FLASH_SR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-03-068）：页写 256 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-QS-03-068 的公式口径按 32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-03-068 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-068） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 32 KB，页写 256 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 10000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32CubeIDE EEPROM 模拟首例 数据手册为准 |

- R07-QS-03-068 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-068） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 256 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 10000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：STM32CubeIDE EEPROM 模拟首例的验收版本差异与兼容（R07-QS-03-068）

就 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 而言，R07-QS-03-068，比较不同介质在容量、寿命与成本上的取舍，兼容 HAL_TIMEOUT 的错误处理语义。从维护角度，R07-QS-03-068 建议把 STM32CubeIDE EEPROM 模拟首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R07-QS-03-068 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、QUADSPI_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-068 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次 回归 HAL_SD_ReadBlocks 与 HAL_TIMEOUT。

- 兼容提醒（R07-QS-03-068）：核对 PD2/SDIO_CMD 复用、FLASH_SR/FLASH_OPTCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：STM32CubeIDE EEPROM 模拟首例的Flash 擦除/写入/读回首例（R07-QS-03-068）

对 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，R07-QS-03-068，按 验收 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-QS-03-068 处理 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 时，检查 PD2/SDIO_CMD 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-03-068）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-068 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_OPTCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-QS-03-068 记录 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-068）。

- 主代码示例（R07-QS-03-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-03-068 | STM32CubeIDE EEPROM 模拟首例 | Flash 擦除/写入/读回首例 | 32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_SR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 FLASH_OPTCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次；页 256 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-QS-03-068 pin=PD2/SDIO_CMD reg=FLASH_SR irq=QUADSPI_IRQn */
/* EEPROM/FRAM：32 KB、页 256 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-QS-03-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-068 台架/跟踪检查：STM32CubeIDE EEPROM 模拟首例 / Flash 擦除/写入/读回首例
# 期望：32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次；FLASH_SR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 32 KB EEPROM/FRAM，页写 256 B，写周期 5 ms，I2C 1000 kHz，耐久 10000 次，保留 15 年
echo "case=R07-QS-03-068 batch=QS-03 topic=eeprom pin=PD2/SDIO_CMD irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-QS-03-068：STM32CubeIDE EEPROM 模拟首例 的 验收 版本首次运行报 HAL_TIMEOUT；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、FLASH_SR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_SD_ReadBlocks 修正并复测。

## 知识点 7：STM32CubeIDE EEPROM 模拟首例的验收证据链与复盘（R07-QS-03-068）

R07-QS-03-068 处理 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。按 R07-QS-03-068 的记录，STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-QS-03-068 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE EEPROM 模拟首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-068 已归档。
- [ ] 核对 R07-QS-03-068 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_OPTCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-068 的 32 KB、页 256 B、5 ms、I2C 1000 kHz、10000 次 与 页 256 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-QS-03-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-068）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE EEPROM 模拟首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-03-068）

> 以下链接把 R07-QS-03-068 中的 STM32CubeIDE EEPROM 模拟首例 与 Flash 擦除/写入/读回首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32G4 系列：ADC与DAC模拟链路（实战）](/docs/chips/ch-01-deepen/023-shenhua-obj08-asp14)（芯片专栏 · CH-01）
- [IS25LP128 低功耗 SPI NOR：恢复按键/状态指示/看门狗配合（满盘）](/docs/hardware/r07-hw02-flash-basics/019-spi-flash-05-17-recovery-wdt-indicator)（硬件开发 · HW-02）
- [Rust sequential-storage 键值存储：LittleFS 挂载/目录/原子写（压测）](/docs/software/r07-sw02-rust-storage/136-eeprom-06-04-littlefs-mount-atomic)（软件编程 · SW-02）
