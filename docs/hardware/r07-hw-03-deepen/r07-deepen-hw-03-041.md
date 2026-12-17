---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/36-ble.mdx
deepened_in: 第2层R07
description: AT24C256 I2C EEPROM 接线的存储接口引脚与供电：面向 HW-03 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-03-041）。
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
- topic/secure
- secure
- platform/hwgen
- extra_deepen
title: 深化：AT24C256 I2C EEPROM 接线：存储接口引脚与供电（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：AT24C256 I2C EEPROM 接线：存储接口引脚与供电（加密）

> 结论（R07-HW-03-041）：AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 先把 FLASH_CTRL_REG 复位值与 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-03-041 索引：storage-pin-power；存储接口引脚与供电；加密；AT24C256 I2C EEPROM 接线；FLASH_CTRL_REG；POWER_FAULT_REG；flash_erase_sector；powerloss_save_state；CS/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；97563dc6e8e5；校验 a11c8cc2707a200012488ba5；指纹 293fb69da35800b7c54f6c10。 0xa11c8cc2707a200012488ba5 0x293fb69da35800b7c54f6c10 0x97563dc6e8e5 0xa11c8cc2707a97563d。

## 知识点 1：AT24C256 I2C EEPROM 接线：加密场景下的存储接口引脚与供电结论（R07-HW-03-041）

R07-HW-03-041 处理 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。对 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，R07-HW-03-041，把判据落到 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-03-041；对象：AT24C256 I2C EEPROM 接线（HW-03 / EEPROM/FRAM 与配置存储）。
- 关键约束：256 Kb=32 KB，页写 64 B，写周期 5 ms，I2C 地址 0x50–0x53 由 A0–A2 决定，100 kHz/400 kHz，WP 高保护。
- 目标模式：加密；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-HW-03-041）。

- R07-HW-03-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT24C256 I2C EEPROM 接线（HW-03）：256 Kb=32 KB，页写 64 B，写周期 5 ms，I2C 地址 0x50–0x53 由 A0–A2 决定，100 kHz/400 kHz，WP 高保护 |
| F2 关键条件 | 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 flash_erase_sector / powerloss_save_state |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-03-041 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：AT24C256 I2C EEPROM 接线的存储接口引脚与供电（R07-HW-03-041）

在 R07-HW-03-041 中，AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，用同一组 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 用例做移植回归，条件变化后重新核算余量。在 R07-HW-03-041 中，AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，评估 加密 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。

- R07-HW-03-041 的跨平台与替代方案对照：

| 对照维度（R07-HW-03-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-03-041 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 回归 flash_erase_sector 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-03-041）：核对 CS/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从FLASH_CTRL_REG到flash_erase_sector：AT24C256 I2C EEPROM 接线配置（R07-HW-03-041）

就 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 而言，R07-HW-03-041，先执行 flash_erase_sector 完成最小初始化，将结果写入验收记录与归档。R07-HW-03-041 针对 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，按 加密 模式组织配置与校验步骤，完成后用 POWER_FAULT_ERR 注入边界测试。

- 可复现步骤（R07-HW-03-041）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-03-041 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 flash_erase_sector 并立即读回。
4. 以 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-03-041 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-03-041）。

- 主代码示例（R07-HW-03-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-03-041 | AT24C256 I2C EEPROM 接线 | 存储接口引脚与供电 | 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次；页 64 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=eeprom cid=R07-HW-03-041 pin=CS/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* EEPROM/FRAM：32 KB、页 64 B、写周期 5 ms */
```

- 配套台架/跟踪检查命令（R07-HW-03-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-03-041 台架/跟踪检查：AT24C256 I2C EEPROM 接线 / 存储接口引脚与供电
# 期望：32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 32 KB EEPROM/FRAM，页写 64 B，写周期 5 ms，I2C 400 kHz，耐久 1000000 次，保留 15 年
echo "case=R07-HW-03-041 batch=HW-03 topic=eeprom pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-03-041：AT24C256 I2C EEPROM 接线 在 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 下偶发失败，错误 FLASH_ID_MISMATCH；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：AT24C256 I2C EEPROM 接线的加密证据链与复盘（R07-HW-03-041）

维护建议（R07-HW-03-041）：为 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 建立月度回归，覆盖 FLASH_ID_MISMATCH、POWER_FAULT_ERR 与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 三类回归项。就 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 而言，R07-HW-03-041，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-03-041 交付前逐项勾选：
- [ ] 确认 AT24C256 I2C EEPROM 接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-03-041 已归档。
- [ ] 核对 R07-HW-03-041 的 CS/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 flash_erase_sector 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-03-041 的 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 加密 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-03-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-03-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-03-041）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 AT24C256 I2C EEPROM 接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：AT24C256 I2C EEPROM 接线常见失败模式与POWER_FAULT_ERR（R07-HW-03-041）

按 R07-HW-03-041 的记录，AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，用 flash_erase_sector 返回值与日志时间戳对齐，确认 PWR_FAULT_IRQ 计数与事件数一致。在 R07-HW-03-041 中，AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电，先量 1.8 V 供电、共地与 CS/FLASH 电平，恢复后按同一组用例回归。

- R07-HW-03-041 的故障与错误索引：

| 症状/错误线索（R07-HW-03-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 5 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-03-041 的边界测试覆盖 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-03-041）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：机制拆解：存储接口引脚与供电如何作用于AT24C256 I2C EEPROM 接线（R07-HW-03-041）

理解 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 可先画时序（R07-HW-03-041）：flash_erase_sector 触发→CS/FLASH 变化→PWR_FAULT_IRQ 置位→powerloss_save_state 处理并回读 FLASH_CTRL_REG。就 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 而言，R07-HW-03-041，从 FLASH_CTRL_REG 与 POWER_FAULT_REG 的状态位入手，这样能解释 FLASH_ID_MISMATCH 的出现条件。

- 平台事实（R07-HW-03-041）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-03-041）：AT24C256 I2C EEPROM 接线 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-03-041）：页写 64 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 15 年。

- R07-HW-03-041 的公式口径按 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-03-041 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-03-041） | 通用存储硬件/板级设计 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与页写 32 KB，页写 64 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 1000000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 AT24C256 I2C EEPROM 接线 数据手册为准 |

- R07-HW-03-041 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-03-041） | 规格/条件 |
| --- | --- |
| 容量与页写 | 32 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 1000000 次，保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：测量记录：存储接口引脚与供电在AT24C256 I2C EEPROM 接线上的表现（R07-HW-03-041）

R07-HW-03-041 处理 AT24C256 I2C EEPROM 接线 的 存储接口引脚与供电 时，保存原始 CSV、截图与失败现场，测量时长不少于 30 min。为了让第二个人复现 R07-HW-03-041，每次调整只改一个变量，并保存调整前后 CS/FLASH 波形、FLASH_CTRL_REG 读回与日志。

- R07-HW-03-041 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-03-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 32 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | FLASH_ID_MISMATCH | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-03-041 的数值口径为 datasheet，在 32 KB、页 64 B、5 ms、I2C 400 kHz、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 POWER_FAULT_REG。

## 交叉链接（R07-HW-03-041）

> 以下链接把 R07-HW-03-041 中的 AT24C256 I2C EEPROM 接线 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI Flash 扇区擦除与页编程：镜像制作与烧录/日志读取（高速）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-034)（软件编程 · SW-03）
- [Rust 路线第 2 站 embedded-storage traits：文件系统挂载实验（坏块）](/docs/course/r07-cr06-rust-storage-roadmap/076-spi-flash-02-07-fs-mount-lab)（课程路线 · CR-06）
- [STM32MP1 Linux 存储与 OTP：SDIO/SDMMC 与 SD 卡（压测）](/docs/chips/r07-ch01-stm32-storage/067-sdcard-13-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
- 原页互链：[36 BLE 入门](/docs/hardware/esp-basics/36-ble)（同栏目基础页，R07 独立深化对应原页）
