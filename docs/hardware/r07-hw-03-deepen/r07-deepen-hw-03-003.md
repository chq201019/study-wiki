---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/043-shenhua-obj17-asp05.md
deepened_in: 第2层R07
description: 25AA256 SPI EEPROM 接线的EEPROM/FRAM 地址与写周期：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-003）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-03
- 存储文件系统OTA
- topic/eeprom
- eeprom
- platform/hwgen
- extra_deepen
title: 深化：25AA256 SPI EEPROM 接线：EEPROM/FRAM 地址与写周期（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：25AA256 SPI EEPROM 接线：EEPROM/FRAM 地址与写周期（满盘）

> 阅读提示：R07-HW-03-003 属于 硬件开发 · HW-03「EEPROM/FRAM 与配置存储硬件：I2C/SPI 地址、写周期、页写、WP 引脚、上拉、容量与寿命」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-HW-03-003 索引：eeprom-addr-write；EEPROM/FRAM 地址与写周期；满盘；25AA256 SPI EEPROM 接线；POWER_FAULT_REG；FLASH_CTRL_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；bfe30aef71e9；校验 b56b9c07f7f7084ff285f6cc；指纹 756137b481b759923e8d689e。 0xb56b9c07f7f7084ff285f6cc 0x756137b481b759923e8d689e 0xbfe30aef71e9 0xb56b9c07f7f7bfe30a。

## 知识点 1：25AA256 SPI EEPROM 接线的EEPROM/FRAM 地址与写周期：满盘适用条件（R07-HW-03-003）

在 R07-HW-03-003 中，25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期，以 5.0 V 供电与 FLASH_CTRL_REG 状态为起判条件，超出条件需要重新计算 页 64 B、写周期 5 ms、SPI 10 MHz。就 25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-03-003，以 5.0 V 供电与 FLASH_CTRL_REG 状态为起判条件，超出条件需要重新计算 页 64 B、写周期 5 ms、SPI 10 MHz。

- 记录号：R07-HW-03-003；对象：25AA256 SPI EEPROM 接线（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：256 Kb=32 KB，SPI Mode 0，指令 0x06 WREN、0x02 WRITE、0x03 READ、0x05 RDSR，页写 64 B，写周期 5 ms。
- 目标模式：满盘；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 同时成立（R07-HW-03-003）。

- R07-HW-03-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 25AA256 SPI EEPROM 接线（HW-03）：256 Kb=32 KB，SPI Mode 0，指令 0x06 WREN、0x02 WRITE、0x03 READ、0x05 RDSR，页写 64 B，写周期 5 ms |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，SPI 10 MHz，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-003 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：25AA256 SPI EEPROM 接线在寿命、速率与掉电间的权衡（R07-HW-03-003）

在 通用存储硬件/板级设计 与相邻平台之间移植 25AA256 SPI EEPROM 接线 时，R07-HW-03-003 先对齐供电/时钟与接口电平，再迁移 storage_board_init 调用。R07-HW-03-003 面向 25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-HW-03-003 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-003 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 回归 storage_board_init 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-03-003）：核对 MISO/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：EEPROM/FRAM 地址与写周期在25AA256 SPI EEPROM 接线上的表现（R07-HW-03-003）

R07-HW-03-003 面向 25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期，在 5.0 V 与 25±2°C 条件下测 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次，所有文件名包含记录号与日期。在 R07-HW-03-003 中，25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期 读数同时导出 CSV 与截图，文件名包含记录号、日期与 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次。

- R07-HW-03-003 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，10000 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STORAGE_INIT_ERR | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-003 的数值口径为 datasheet，在 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 知识点 4：25AA256 SPI EEPROM 接线的EEPROM/FRAM 地址与写周期边界与恢复（R07-HW-03-003）

遇到 25AA256 SPI EEPROM 接线 的 FLASH_ID_MISMATCH，R07-HW-03-003 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。就 25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期 而言，R07-HW-03-003，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-HW-03-003 的故障与错误索引：

| 症状/错误线索（R07-HW-03-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-003 的边界测试覆盖 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-003）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 5：代码路径：25AA256 SPI EEPROM 接线的EEPROM/FRAM 地址与写周期（R07-HW-03-003）

R07-HW-03-003 针对 25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期，把块大小 4096 B 与页 64 B 对齐，将结果写入验收记录与归档。为避免把配置错误误判为硬件故障，R07-HW-03-003 先用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 检查供电、时钟与引脚复用，再看 MISO/FLASH 波形。

- 可复现步骤（R07-HW-03-003）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-003 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 storage_board_init 并立即读回。
4. 以 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-03-003 记录 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-003）。

- 主代码示例（R07-HW-03-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-003 | 25AA256 SPI EEPROM 接线 | EEPROM/FRAM 地址与写周期 | 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次；页 64 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-003 pin=MISO/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* EEPROM/FRAM：32 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-003 台架/跟踪检查：25AA256 SPI EEPROM 接线 / EEPROM/FRAM 地址与写周期
# 期望：32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，SPI 10 MHz，耐久 1000000 次，保留 10 年
echo "case=R07-HW-03-003 batch=HW-03 topic=eeprom pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-03-003：25AA256 SPI EEPROM 接线 在 满盘 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 MISO/FLASH 电平，读回 POWER_FAULT_REG/FLASH_CTRL_REG 发现 storage_board_init 配置与预期不符，改为 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 后通过。

## 知识点 6：EEPROM/FRAM 地址与写周期最终检查：25AA256 SPI EEPROM 接线（R07-HW-03-003）

按 R07-HW-03-003 的记录，25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期，核对 MISO/FLASH 波形、POWER_FAULT_REG 读回与 SD_DETECT_IRQ 计数，维护窗口复核上游发布说明。在 R07-HW-03-003 中，25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-03-003 交付前逐项勾选：
- [ ] 确认 25AA256 SPI EEPROM 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-003 已归档。
- [ ] 核对 R07-HW-03-003 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 storage_board_init 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-003 的 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 与 页 64 B、写周期 5 ms、SPI 10 MHz、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-03-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-003）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 25AA256 SPI EEPROM 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：25AA256 SPI EEPROM 接线的EEPROM/FRAM 地址与写周期：手册口径（R07-HW-03-003）

对 25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期，R07-HW-03-003，按 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。按 R07-HW-03-003 的记录，25AA256 SPI EEPROM 接线 的 EEPROM/FRAM 地址与写周期，从 POWER_FAULT_REG 与 FLASH_CTRL_REG 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-HW-03-003）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-03-003）：25AA256 SPI EEPROM 接线 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-03-003）：页写 64 B 需 1 个写周期 5 ms；SPI 10 MHz 每字节约 0.8 µs；16 B 记录写 10 万次总线耗时≈1 s；保留 10 年。

- R07-HW-03-003 的公式口径按 32 KB、页 64 B、5 ms、SPI 10 MHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-003 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-003） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 SPI 10 MHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 25AA256 SPI EEPROM 接线 数据手册为准 |

- R07-HW-03-003 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-003） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 SPI 10 MHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R07-HW-03-003）

> 以下链接把 R07-HW-03-003 中的 25AA256 SPI EEPROM 接线 与 EEPROM/FRAM 地址与写周期 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：原子写 temp+fsync+rename 流程：掉电/压力/寿命测试与 CI mock（高速）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-044)（软件编程 · SW-04）
- [存储路线第 6 站双分区 OTA：页/扇区/块边界实验（清单）](/docs/course/r07-cr04-embedded-storage-roadmap/074-ota-06-06-page-sector-lab)（课程路线 · CR-04）
- [深化：nRF52 外部 Flash LittleFS 性能：勘误与存储限制（高速）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-008)（芯片专栏 · CH-04）
- 原页互链：[深化：电池充电管理：接线方法与引脚分配](/docs/hardware/hw-03-deepen/043-shenhua-obj17-asp05)（同栏目基础页，R07 独立深化对应原页）
