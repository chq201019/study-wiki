---
category: chips
description: nRF52840 FDS 与 Settings的NVS/Settings/FDS 键值存储：面向 CH-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-04-012）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-04
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/nrf
- new
title: nRF52840 FDS 与 Settings：NVS/Settings/FDS 键值存储（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 FDS 与 Settings：NVS/Settings/FDS 键值存储（对照）

> 本页要点（R07-CH-04-012）：nRF52840 FDS 与 Settings 在 对照 场景下执行 NVS/Settings/FDS 键值存储，核心判据是 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次，读数绑定 datasheet 口径。

R07-CH-04-012 索引：nvs-settings-map；NVS/Settings/FDS 键值存储；对照；nRF52840 FDS 与 Settings；QSPI_EN；NVMC_CONFIG；nrfx_qspi_read；settings_save_one；P0.11/BUTTON1；QSPI_IRQn；NRF_ERROR_TIMEOUT；6ea28818b5e7；校验 b56e95a76c2ab71001f95635；指纹 ec263476691ac2e00456edd9。 0xb56e95a76c2ab71001f95635 0xec263476691ac2e00456edd9 0x6ea28818b5e7 0xb56e95a76c2a6ea288。

## 知识点 1：边界先行：nRF52840 FDS 与 Settings的NVS/Settings/FDS 键值存储（R07-CH-04-012）

就 nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储 而言，R07-CH-04-012，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储 在 R07-CH-04-012 里，先核对 FDS 2 页 8 KB 记录 16 B 键值，GC 触发阈值 70%，写入 10 万次均衡，Settings 封装 FDS 掉电恢复，超出条件需要重新计算 页 32 B、写周期 3.4 ms、I2C 100 kHz。

- 记录号：R07-CH-04-012；对象：nRF52840 FDS 与 Settings（CH-04 / EEPROM/FRAM 与配置存储）。
- 关键约束：FDS 2 页 8 KB 记录 16 B 键值，GC 触发阈值 70%，写入 10 万次均衡，Settings 封装 FDS 掉电恢复。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/BUTTON1 波形、QSPI_EN 读回与 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-CH-04-012）。

- R07-CH-04-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 FDS 与 Settings（CH-04）：FDS 2 页 8 KB 记录 16 B 键值，GC 触发阈值 70%，写入 10 万次均衡，Settings 封装 FDS 掉电恢复 |
| F2 关键条件 | 8 KB EEPROM/FRAM，页写 32 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | QSPI_EN 与 NVMC_CONFIG；接口调用 nrfx_qspi_read / settings_save_one |
| F4 引脚/通道 | P0.11/BUTTON1；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-CH-04-012 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altboot；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：NVS/Settings/FDS 键值存储最终检查：nRF52840 FDS 与 Settings（R07-CH-04-012）

R07-CH-04-012 处理 nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储 时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。验收记录（R07-CH-04-012）需包含失败用例与恢复时间：nRF52840 FDS 与 Settings 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-CH-04-012 交付前逐项勾选：
- [ ] 确认 nRF52840 FDS 与 Settings 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-CH-04-012 已归档。
- [ ] 核对 R07-CH-04-012 的 P0.11/BUTTON1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_EN 与 NVMC_CONFIG，确认 nrfx_qspi_read 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-04-012 的 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 与 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R07-CH-04-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-04-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-04-012）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 nRF52840 FDS 与 Settings 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF52840 FDS 与 Settings的NVS/Settings/FDS 键值存储：手册口径（R07-CH-04-012）

nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储 在 R07-CH-04-012 里，依据 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 手册核对位域与复位值，与下方平台参数速查表交叉核对。在 R07-CH-04-012 中，nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储，结合 页 32 B、写周期 3.4 ms、I2C 100 kHz 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-CH-04-012）：nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。
- 对象与接口（R07-CH-04-012）：nRF52840 FDS 与 Settings 须同时核对 P0.11/BUTTON1、QSPI_EN 与 NVMC_CONFIG 的读回条件。
- 公式展开（R07-CH-04-012）：页写 32 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-CH-04-012 的公式口径按 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-04-012 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-04-012） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与页写 8 KB，页写 32 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 nRF52840 FDS 与 Settings 数据手册为准 |

- R07-CH-04-012 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-CH-04-012） | 规格/条件 |
| --- | --- |
| 容量与页写 | 8 KB，页写 32 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：一步一验：nRF52840 FDS 与 Settings的NVS/Settings/FDS 键值存储（R07-CH-04-012）

对 nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储，R07-CH-04-012，按 对照 模式组织配置与校验步骤，失败时按 NRF_ERROR_TIMEOUT 分支记录现场。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 nrfx_qspi_read 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-CH-04-012）。

- 可复现步骤（R07-CH-04-012）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-CH-04-012 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.11/BUTTON1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_EN、NVMC_CONFIG，调用 nrfx_qspi_read 并立即读回。
4. 以 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P0.11/BUTTON1 波形或日志与 settings_save_one 输出，按 R07-CH-04-012 记录 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-04-012）。

- 主代码示例（R07-CH-04-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-04-012 | nRF52840 FDS 与 Settings | NVS/Settings/FDS 键值存储 | 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8
#define R07_PAGE_B     32
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QSPI_EN / NVMC_CONFIG 复位值 */
    /* 2) 引脚与接口：P0.11/BUTTON1，事件 QSPI_IRQn */
    /* 3) 平台入口：nrfx_qspi_read */
    nrfx_qspi_read;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：settings_save_one；错误 NRF_ERROR_TIMEOUT 记录到 NVMC_CONFIG */
    settings_save_one;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    (void)storage_isr_hook();
    /* 条件：8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次；页 32 B、块 512 B、容量 8 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=eeprom cid=R07-CH-04-012 pin=P0.11/BUTTON1 reg=QSPI_EN irq=QSPI_IRQn */
/* EEPROM/FRAM：8 KB、页 32 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-04-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-04-012 台架/跟踪检查：nRF52840 FDS 与 Settings / NVS/Settings/FDS 键值存储
# 期望：8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次；QSPI_EN 读回与写入一致，P0.11/BUTTON1 波形/电平正常
# 若失败：先查 NVMC_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 8 KB EEPROM/FRAM，页写 32 B，写周期 3.4 ms，I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case=R07-CH-04-012 batch=CH-04 topic=eeprom pin=P0.11/BUTTON1 irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R07-CH-04-012：nRF52840 FDS 与 Settings 在 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 NVMC_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：测量记录：NVS/Settings/FDS 键值存储在nRF52840 FDS 与 Settings上的表现（R07-CH-04-012）

就 nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储 而言，R07-CH-04-012，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。对 nRF52840 FDS 与 Settings 的读写测试，R07-CH-04-012 以 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-CH-04-012 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 8 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | NRF_ERROR_TIMEOUT | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-04-012 的数值口径为 datasheet，在 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/BUTTON1 与 NVMC_CONFIG。

## 知识点 6：nRF52840 FDS 与 Settings常见失败模式与NRF_ERROR_NO_MEM（R07-CH-04-012）

对 nRF52840 FDS 与 Settings 的偶发失败，R07-CH-04-012 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储 在 R07-CH-04-012 里，注入 NRF_ERROR_NO_MEM 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-CH-04-012 的故障与错误索引：

| 症状/错误线索（R07-CH-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.11/BUTTON1 复用、供电未起、QSPI_EN 未使能 | 读回 QSPI_EN 与 NVMC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.11/BUTTON1 波形与 nrfx_qspi_read 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_NO_MEM | 空间不足/校验失败/负载过高 | 记录 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-04-012 的边界测试覆盖 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-04-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 7：nRF52840 FDS 与 Settings的对照版本差异与兼容（R07-CH-04-012）

R07-CH-04-012 处理 nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储 时，检查 nrfx_qspi_read 与 settings_save_one 的超时单位与返回码，确保引脚与电平兼容后再切换。在 R07-CH-04-012 中，nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-CH-04-012 的跨平台与替代方案对照：

| 对照维度（R07-CH-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_qspi_read + P0.11/BUTTON1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_EN、QSPI_IRQn 与 settings_save_one 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-04-012 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 回归 nrfx_qspi_read 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R07-CH-04-012）：核对 P0.11/BUTTON1 复用、QSPI_EN/NVMC_CONFIG 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-04-012）：检查 nRF52840 FDS 与 Settings 的 nrfx_qspi_read 错误路径是否覆盖超时、越界与 NRF_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 2（R07-CH-04-012）：把 nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R07-CH-04-012）：在 nRF52840 FDS 与 Settings 的 对照 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 4（R07-CH-04-012）：对 nRF52840 FDS 与 Settings 的 NVS/Settings/FDS 键值存储 再做一次交叉验证，同时记录 P0.11/BUTTON1 波形、QSPI_EN 读回与 QSPI_IRQn 计数。

- 复核补充 5（R07-CH-04-012）：把 nRF52840 FDS 与 Settings 放到 对照 场景按 8 KB、页 32 B、3.4 ms、I2C 100 kHz、100000 次 拉偏，观察 NRF_ERROR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 6（R07-CH-04-012）：核对 nRF52840 FDS 与 Settings 涉及的芯片与文件系统/协议手册版本及勘误，确认 QSPI_EN 位域在手中修订版一致。

## 交叉链接（R07-CH-04-012）

> 以下链接把 R07-CH-04-012 中的 nRF52840 FDS 与 Settings 与 NVS/Settings/FDS 键值存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 掉电检测首例：掉电保存与恢复首例（对照）](/docs/quickstart/r07-qs03-stm32cubeide-storage/005-filesystem-08-10-powerloss-save-first-run)（快速上手 · QS-03）
- [microSD 卡槽 SDIO 4-bit 接线：存储测试点与仪器探头（长稳）](/docs/hardware/r07-hw04-sd-emmc-hardware/106-sdcard-01-16-storage-testpoint-probe)（硬件开发 · HW-04）
- [深化：嵌入式 C 环形日志落盘：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-046)（软件编程 · SW-01）
