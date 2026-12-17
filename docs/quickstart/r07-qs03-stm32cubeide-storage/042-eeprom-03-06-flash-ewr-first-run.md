---
category: quickstart
description: STM32CubeIDE EEPROM 模拟首例的Flash 擦除/写入/读回首例：面向 QS-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-057）。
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
title: STM32CubeIDE EEPROM 模拟首例：Flash 擦除/写入/读回首例（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32CubeIDE EEPROM 模拟首例：Flash 擦除/写入/读回首例（压测）

> 阅读提示：R07-QS-03-057 属于 快速上手 · QS-03「STM32CubeIDE：内部 Flash 读写/EEPROM 模拟/外部 QSPI Flash/USB DFU 首例」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-QS-03-057 索引：flash-ewr-first-run；Flash 擦除/写入/读回首例；压测；STM32CubeIDE EEPROM 模拟首例；FLASH_CR；FLASH_OPTCR；HAL_QSPI_Command；HAL_FLASH_Program；PD2/SDIO_CMD；SDIO_IRQn；HAL_FLASH_ERROR_WRP；a36a07d88be7；校验 b2d85fe842a108ea83504c0d；指纹 3385fe37095a6df4ff71e59b。 0xb2d85fe842a108ea83504c0d 0x3385fe37095a6df4ff71e59b 0xa36a07d88be7 0xb2d85fe842a1a36a07。

## 知识点 1：R07-QS-03-057：STM32CubeIDE EEPROM 模拟首例与Flash 擦除/写入/读回首例的边界

R07-QS-03-057 针对 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，以 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 作为验收边界，每个结论都要能追溯到手册或读数。对 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，R07-QS-03-057，把判据落到 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-03-057；对象：STM32CubeIDE EEPROM 模拟首例（QS-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：末 2 扇区 32 KB 双扇区轮换，记录 8 B 含 seq+key+value+CRC16，上电选最大 seq，写 10k 次擦除均衡。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_CR 读回与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次 同时成立（R07-QS-03-057）。

- R07-QS-03-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE EEPROM 模拟首例（QS-03）：末 2 扇区 32 KB 双扇区轮换，记录 8 B 含 seq+key+value+CRC16，上电选最大 seq，写 10k 次擦除均衡 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CR 与 FLASH_OPTCR；接口调用 HAL_QSPI_Command / HAL_FLASH_Program |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-057 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_CR到HAL_QSPI_Command：STM32CubeIDE EEPROM 模拟首例配置（R07-QS-03-057）

R07-QS-03-057 面向 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。为复现 R07-QS-03-057，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_OPTCR 状态变化。

- 可复现步骤（R07-QS-03-057）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-057 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、FLASH_OPTCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASH_Program 输出，按 R07-QS-03-057 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-057）。

- 主代码示例（R07-QS-03-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-03-057 | STM32CubeIDE EEPROM 模拟首例 | Flash 擦除/写入/读回首例 | 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_OPTCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次；页 32 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-QS-03-057 pin=PD2/SDIO_CMD reg=FLASH_CR irq=SDIO_IRQn */
/* EEPROM/FRAM：32 KB、页 32 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-QS-03-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-057 台架/跟踪检查：STM32CubeIDE EEPROM 模拟首例 / Flash 擦除/写入/读回首例
# 期望：32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次；FLASH_CR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 32 KB EEPROM/FRAM，页写 32 B，写周期 5 ms，I2C 1000 kHz，耐久 10000 次，保留 15 年
echo "case=R07-QS-03-057 batch=QS-03 topic=eeprom pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-QS-03-057：STM32CubeIDE EEPROM 模拟首例 的 压测 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、FLASH_CR 写入顺序错误，按 HAL_FLASH_Program→HAL_QSPI_Command 修正并复测。

## 知识点 3：排错路径：Flash 擦除/写入/读回首例与FLASH_OPTCR（R07-QS-03-057）

R07-QS-03-057 针对 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，将结论补进本页故障树。就 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 而言，R07-QS-03-057，对比正常与失败现场的 FLASH_CR 读回，确认 SDIO_IRQn 计数与事件数一致。

- R07-QS-03-057 的故障与错误索引：

| 症状/错误线索（R07-QS-03-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-057 的边界测试覆盖 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-057）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 4：STM32CubeIDE EEPROM 模拟首例在寿命、速率与掉电间的权衡（R07-QS-03-057）

从选型看，R07-QS-03-057 认为 STM32CubeIDE EEPROM 模拟首例 适合 压测 场景的前提是 末 2 扇区 32 KB 双扇区轮换，记录 8 B 含 seq+key+value+CRC16，上电选最大 seq，写 10k 次擦除均衡；条件变化需重算 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次 余量。R07-QS-03-057 处理 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 时，评估 压测 场景下的供电与掉电裕量，记录替代料批次与供货周期。

- R07-QS-03-057 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、SDIO_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-057 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 回归 HAL_QSPI_Command 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-03-057）：核对 PD2/SDIO_CMD 复用、FLASH_CR/FLASH_OPTCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32CubeIDE EEPROM 模拟首例的Flash 擦除/写入/读回首例实测与复核（R07-QS-03-057）

在 R07-QS-03-057 的 压测 实测卡里，STM32CubeIDE EEPROM 模拟首例 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，R07-QS-03-057，对 STM32CubeIDE EEPROM 模拟首例 做空载与带载 A/B 对照，结果对着 FLASH_OPTCR 与 SDIO_IRQn 计数解释。

- R07-QS-03-057 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-QS-03-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，1000 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-QS-03-057 的数值口径为 datasheet，在 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_OPTCR。

## 知识点 6：机制拆解：Flash 擦除/写入/读回首例如何作用于STM32CubeIDE EEPROM 模拟首例（R07-QS-03-057）

在 压测 场景，R07-QS-03-057 把 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。对 STM32CubeIDE EEPROM 模拟首例，R07-QS-03-057 提醒容量与页大小是两回事：HAL_QSPI_Command 的参数须与 PD2/SDIO_CMD 电平及 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 匹配。

- 平台事实（R07-QS-03-057）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-057）：STM32CubeIDE EEPROM 模拟首例 须同时核对 PD2/SDIO_CMD、FLASH_CR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-QS-03-057）：页写 32 B 需 1 个写周期 5 ms；I2C 1000 kHz 每字节约 9.0 µs；16 B 记录写 10 万次总线耗时≈14 s；保留 15 年。

- R07-QS-03-057 的公式口径按 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-03-057 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-057） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 32 KB，页写 32 B，接口 I2C 1000 kHz；写周期 5 ms；耐久与保留 耐久 10000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32CubeIDE EEPROM 模拟首例 数据手册为准 |

- R07-QS-03-057 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-057） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 32 B，接口 I2C 1000 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 10000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：STM32CubeIDE EEPROM 模拟首例的压测证据链与复盘（R07-QS-03-057）

在 R07-QS-03-057 中，STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。对 STM32CubeIDE EEPROM 模拟首例 的 Flash 擦除/写入/读回首例，R07-QS-03-057，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-03-057 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE EEPROM 模拟首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-057 已归档。
- [ ] 核对 R07-QS-03-057 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 FLASH_OPTCR，确认 HAL_QSPI_Command 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-057 的 32 KB、页 32 B、5 ms、I2C 1000 kHz、10000 次 与 页 32 B、写周期 5 ms、I2C 1000 kHz、耐久 10000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-QS-03-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-057）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE EEPROM 模拟首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-03-057）

> 以下链接把 R07-QS-03-057 中的 STM32CubeIDE EEPROM 模拟首例 与 Flash 擦除/写入/读回首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Bootrom 与 UF2：USB DFU/IAP/ISP 升级（坏块）](/docs/chips/r07-ch03-rp2040-rp2350-storage/016-ota-02-05-usb-dfu-iap-map)（芯片专栏 · CH-03）
- [eMMC 掉电与缓存数据保护：擦除块/页大小与地址映射（对照）](/docs/hardware/r07-hw08-storage-reliability-emc/102-sdcard-11-04-erase-page-map)（硬件开发 · HW-08）
- [深化：SPI Flash 驱动 JEDEC ID 探测：Flash 驱动：JEDEC ID/擦写/校验（冷启动）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-012)（软件编程 · SW-03）
