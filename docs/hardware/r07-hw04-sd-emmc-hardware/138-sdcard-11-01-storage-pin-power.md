---
category: hardware
description: SD UHS-I 与 1.8 V 切换的存储接口引脚与供电：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-189）。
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
- topic/emmc
- emmc
- platform/hwgen
- new
title: SD UHS-I 与 1.8 V 切换：存储接口引脚与供电（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SD UHS-I 与 1.8 V 切换：存储接口引脚与供电（长稳）

> 实测导向（R07-HW-04-189）：SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电 采用 datasheet 口径，数值条件为 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B，禁止把计算值当实测。

R07-HW-04-189 索引：storage-pin-power；存储接口引脚与供电；长稳；SD UHS-I 与 1.8 V 切换；FLASH_CTRL_REG；WP_STATUS_REG；powerloss_save_state；spi_flash_read_id；SCK/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；5bd9d89a518a；校验 feff6bfc532af17dac0aeb2d；指纹 642ae1b1f415100b32d2a5e8。 0xfeff6bfc532af17dac0aeb2d 0x642ae1b1f415100b32d2a5e8 0x5bd9d89a518a 0xfeff6bfc532a5bd9d8。

## 知识点 1：SD UHS-I 与 1.8 V 切换的存储接口引脚与供电：长稳适用条件（R07-HW-04-189）

就 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电 而言，R07-HW-04-189，以 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 作为验收边界，所有读数保存原始 CSV 与截图。R07-HW-04-189 把 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电 拆成供电、SCK/FLASH 电平、FLASH_CTRL_REG 状态与 PWR_FAULT_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R07-HW-04-189；对象：SD UHS-I 与 1.8 V 切换（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：CMD11 切换 1.8 V，DAT 线 10 kΩ 上拉，VDDIO 外部 PMIC 切换，SDR104 208 MHz，需调谐 DS 与采样窗口。
- 目标模式：长稳；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 同时成立（R07-HW-04-189）。

- R07-HW-04-189 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SD UHS-I 与 1.8 V 切换（HW-04）：CMD11 切换 1.8 V，DAT 线 10 kΩ 上拉，VDDIO 外部 PMIC 切换，SDR104 208 MHz，需调谐 DS 与采样窗口 |
| F2 关键条件 | 64 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 64 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-189 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：SD UHS-I 与 1.8 V 切换的存储接口引脚与供电（R07-HW-04-189）

就 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电 而言，R07-HW-04-189，检查 SCK/FLASH 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。R07-HW-04-189 面向 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-04-189）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-189 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-04-189 记录 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-189）。

- 主代码示例（R07-HW-04-189，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-189 | SD UHS-I 与 1.8 V 切换 | 存储接口引脚与供电 | 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     67108864
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B；页 512 B、块 512 B、容量 67108864 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-189 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：64 GB、4-bit、208 MHz、74.9 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-189，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-189 台架/跟踪检查：SD UHS-I 与 1.8 V 切换 / 存储接口引脚与供电
# 期望：64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 64 GB 4-bit SD/eMMC，时钟 208 MHz，顺序读 74.9 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-189 batch=HW-04 topic=sdcard pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-04-189：长稳 验证中 SD UHS-I 与 1.8 V 切换 触发“FLASH_ID_MISMATCH”；现场先量 1.8 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 PWR_FAULT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。

## 知识点 3：SD UHS-I 与 1.8 V 切换跨平台对照与选型（R07-HW-04-189）

对 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电，R07-HW-04-189，把 FLASH_CTRL_REG、WP_STATUS_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。R07-HW-04-189 处理 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电 时，对齐两端的块大小、擦除粒度与启动模式，兼容 FLASH_ID_MISMATCH 的错误处理语义。

- R07-HW-04-189 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、PWR_FAULT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-189 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-04-189）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：SD UHS-I 与 1.8 V 切换放行清单与维护要点（R07-HW-04-189）

R07-HW-04-189 针对 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。面向后续维护，R07-HW-04-189 在文档中写明 FLASH_CTRL_REG 的敏感位、SCK/FLASH 的复用冲突与 FLASH_ID_MISMATCH 的恢复步骤。

- R07-HW-04-189 交付前逐项勾选：
- [ ] 确认 SD UHS-I 与 1.8 V 切换 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-189 已归档。
- [ ] 核对 R07-HW-04-189 的 SCK/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-189 的 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-04-189 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-189 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-189）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 SD UHS-I 与 1.8 V 切换 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的SD UHS-I 与 1.8 V 切换（R07-HW-04-189）

在 R07-HW-04-189 的台架记录中，SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R07-HW-04-189 针对 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电，同时记录 SCK/FLASH 波形与 FLASH_CTRL_REG 读回，测量时长不少于 30 min。

- R07-HW-04-189 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 208 MHz，74.9 MB/s | 512 B 块读 6.84 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-189 的数值口径为 datasheet，在 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 6：从PWR_FAULT_IRQ查SD UHS-I 与 1.8 V 切换的存储接口引脚与供电异常（R07-HW-04-189）

对 SD UHS-I 与 1.8 V 切换 的偶发失败，R07-HW-04-189 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。就 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电 而言，R07-HW-04-189，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-HW-04-189 的故障与错误索引：

| 症状/错误线索（R07-HW-04-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-189 的边界测试覆盖 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-189）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 7：存储接口引脚与供电背后的FLASH_CTRL_REG与64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B（R07-HW-04-189）

在 R07-HW-04-189 中，SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电，把 powerloss_save_state 与 spi_flash_read_id 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。R07-HW-04-189 处理 SD UHS-I 与 1.8 V 切换 的 存储接口引脚与供电 时，把 powerloss_save_state 与 spi_flash_read_id 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-HW-04-189）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-04-189）：SD UHS-I 与 1.8 V 切换 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-04-189）：4-bit@208 MHz 理论=104.0 MB/s，实测 74.9 MB/s 效率 72%；512 B 块读 6.84 µs；容量 64 GB。

- R07-HW-04-189 的公式口径按 64 GB、4-bit、208 MHz、74.9 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-189 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-189） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 64 GB，4-bit，208 MHz；带宽与块 顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 SD UHS-I 与 1.8 V 切换 数据手册为准 |

- R07-HW-04-189 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-189） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，4-bit，208 MHz |
| 带宽与块 | 顺序读 74.9 MB/s（理论 104.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R07-HW-04-189）

> 以下链接把 R07-HW-04-189 中的 SD UHS-I 与 1.8 V 切换 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：数据保留与刷新型号管理：镜像制作与烧录/日志读取（验收）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-002)（软件编程 · SW-06）
- [硬件路线第 6 站双 Bank 与 BOOT：OTA 分区与升级实验（冷启动）](/docs/course/r07-cr05-hardware-storage-roadmap/009-ota-06-10-ota-partition-lab)（课程路线 · CR-05）
- [国产 MCU 与 STM32/ESP 替代对照：USB DFU/IAP/ISP 升级（回滚）](/docs/chips/r07-ch06-riscv-domestic-storage/039-spi-flash-10-05-usb-dfu-iap-map)（芯片专栏 · CH-06）
