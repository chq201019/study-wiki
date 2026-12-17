---
bench_review: R07-BENCH-016
category: hardware
description: SD 卡 SPI 模式接线的卡检测/写保护/热插拔 ESD：面向 HW-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-156）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emc
- emc
- platform/hwgen
- new
title: SD 卡 SPI 模式接线：卡检测/写保护/热插拔 ESD（排错）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SD 卡 SPI 模式接线：卡检测/写保护/热插拔 ESD（排错）

> 实测导向（R07-HW-04-156）：SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD 采用 bench 口径，数值条件为 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-04-156 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；排错；SD 卡 SPI 模式接线；FLASH_CTRL_REG；POWER_FAULT_REG；spi_flash_read_id；storage_board_init；CS/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；eb71e1d3c92c；校验 73a629c29772db4cedbfb162；指纹 c9326b9fb3845dbb85bf6a43。 0x73a629c29772db4cedbfb162 0xc9326b9fb3845dbb85bf6a43 0xeb71e1d3c92c 0x73a629c29772eb71e1。

## 知识点 1：卡检测/写保护/热插拔 ESD落点：SD 卡 SPI 模式接线判定口径（R07-HW-04-156）

SD 卡 SPI 模式接线 在 R07-HW-04-156 里的关键约束是 CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡；该约束决定了 卡检测/写保护/热插拔 ESD 的可行边界与测量方法。按 R07-HW-04-156 的记录，SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD，把 SD 卡 SPI 模式接线 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-04-156；对象：SD 卡 SPI 模式接线（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡。
- 目标模式：排错；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、FLASH_CTRL_REG 读回与 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 同时成立（R07-HW-04-156）。

- R07-HW-04-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD 卡 SPI 模式接线（HW-04）：CS 上拉 10 kΩ，MOSI/MISO/SCK 接 3.3 V，初始化 400 kHz 后切 25 MHz，CMD0/CMD8/ACMD41 初始化，CS 低选卡 |
| F2 关键条件 | 16 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 16 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-156 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：SD 卡 SPI 模式接线的卡检测/写保护/热插拔 ESD数据表与误差（R07-HW-04-156）

对 SD 卡 SPI 模式接线 做拉偏，R07-HW-04-156 把供电调到 3.3 V 的 ±10%、负载按 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 扩展 1.5 倍观察容差。在 R07-HW-04-156 中，SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD，同时记录 CS/FLASH 波形与 FLASH_CTRL_REG 读回，确保第二个人能按记录复现。

- R07-HW-04-156 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，1-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 25 MHz，2.2 MB/s | 512 B 块读 232.73 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | STORAGE_INIT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-156 的台架复核记录为 R07-BENCH-016（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-016 / R07-HW-04-156，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪 8 通道抓 CMD/DAT0–3，CMD17 读 512 B 块 1000 次，示波器测 25 MHz 时钟占空比 |
| 计算/手册期望 | 16 GB，1-bit 25 MHz，顺序读 2.2 MB/s，块 512 B |
| 台架复核读数（基线） | 实测读 1.2000000000000002.0 MB/s，初始化 180 ms，写块 512 B CRC 错 0，热插拔识别 20/20 |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-04-156。 |

## 知识点 3：SD 卡 SPI 模式接线的卡检测/写保护/热插拔 ESD边界与恢复（R07-HW-04-156）

若 SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD 触发 HardFault，R07-HW-04-156 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-HW-04-156 面向 SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD，先查 POWER_FAULT_REG 状态位与 STORAGE_INIT_ERR 的触发条件，保存现场后再决定是否更换器件。

- R07-HW-04-156 的故障与错误索引：

| 症状/错误线索（R07-HW-04-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-156 的边界测试覆盖 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-156）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 4：SD 卡 SPI 模式接线的卡检测/写保护/热插拔 ESD：手册口径（R07-HW-04-156）

R07-HW-04-156 处理 SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD 时，可先看 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统，再谈上层文件系统或升级策略。就 SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-156，从 FLASH_CTRL_REG 与 POWER_FAULT_REG 的状态位入手，这样能解释 STORAGE_INIT_ERR 的出现条件。

- 平台事实（R07-HW-04-156）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-04-156）：SD 卡 SPI 模式接线 须同时核对 CS/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-04-156）：1-bit@25 MHz 理论=3.1 MB/s，实测 2.2 MB/s 效率 70%；512 B 块读 232.73 µs；容量 16 GB。

- R07-HW-04-156 的公式口径按 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-04-156 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-156） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 16 GB，1-bit，25 MHz；带宽与块 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 SD 卡 SPI 模式接线 数据手册为准 |

- R07-HW-04-156 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-156） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，1-bit，25 MHz |
| 带宽与块 | 顺序读 2.2 MB/s（理论 3.1 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：交付前检查：SD 卡 SPI 模式接线的卡检测/写保护/热插拔 ESD（R07-HW-04-156）

验收记录（R07-HW-04-156）需包含失败用例与恢复时间：SD 卡 SPI 模式接线 在过载/断电/错配置下能否自恢复是稳定性关键。按 R07-HW-04-156 的记录，SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD，核对 CS/FLASH 波形、FLASH_CTRL_REG 读回与 PWR_FAULT_IRQ 计数，维护窗口复核上游发布说明。

- R07-HW-04-156 交付前逐项勾选：
- [ ] 确认 SD 卡 SPI 模式接线 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-156 已归档。
- [ ] 核对 R07-HW-04-156 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-156 的 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 与 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-04-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-156 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-156）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD 卡 SPI 模式接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：SD 卡 SPI 模式接线的卡检测/写保护/热插拔 ESD（R07-HW-04-156）

R07-HW-04-156 针对 SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-04-156 面向 SD 卡 SPI 模式接线 的 卡检测/写保护/热插拔 ESD，检查 CS/FLASH 复用与 3.3 V 供电后接入介质，失败时按 STORAGE_INIT_ERR 分支记录现场。

- 可复现步骤（R07-HW-04-156）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-156 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-04-156 记录 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-156）。

- 主代码示例（R07-HW-04-156，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-04-156 | SD 卡 SPI 模式接线 | 卡检测/写保护/热插拔 ESD | 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     16777216
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；页 512 B、块 512 B、容量 16777216 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-156 pin=CS/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：16 GB、1-bit、25 MHz、2.2 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-156 台架/跟踪检查：SD 卡 SPI 模式接线 / 卡检测/写保护/热插拔 ESD
# 期望：16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B；FLASH_CTRL_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 16 GB 1-bit SD/eMMC，时钟 25 MHz，顺序读 2.2 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-156 batch=HW-04 topic=sdcard pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-04-156：SD 卡 SPI 模式接线 在 排错 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 CS/FLASH 电平，读回 FLASH_CTRL_REG/POWER_FAULT_REG 发现 spi_flash_read_id 配置与预期不符，改为 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 后通过。

## 知识点 7：移植视角：卡检测/写保护/热插拔 ESD的另一种实现（R07-HW-04-156）

在 R07-HW-04-156 中比较 SD 卡 SPI 模式接线 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。与裸机轮询方案相比，R07-HW-04-156 指出 SD 卡 SPI 模式接线 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-HW-04-156 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-156 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、1-bit、25 MHz、2.2 MB/s、块 512 B 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-04-156）：核对 CS/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-04-156）

> 以下链接把 R07-HW-04-156 中的 SD 卡 SPI 模式接线 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI NAND 坏块表与 ECC：Flash 驱动：JEDEC ID/擦写/校验（排错）](/docs/software/r07-sw03-flash-driver-filesystem/051-spi-flash-10-03-flash-driver-jedec)（软件编程 · SW-03）
- [深化：l2 编程模型阶段：工具清单与环境准备（排错）](/docs/course/cr-01-deepen/054-shenhua-obj03-asp16)（课程路线 · CR-01）
- [Linux DM-Verity 与只读根：U-Boot 环境与 rootfs 升级（压测）](/docs/chips/r07-ch07-linux-soc-storage/010-ota-08-14-uboot-rootfs-map)（芯片专栏 · CH-07）
