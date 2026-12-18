import type { DialogueTree } from './types'

/** Dialogue trees keyed by NpcDef.dialogueId. Every tree starts at the 'start' node. */
export const dialogues: Record<string, DialogueTree> = {
  'sage-mira': {
    start: {
      speaker: 'Sage Mira',
      text: 'Welcome, defender! I am Sage Mira, keeper of the Great Hall. What can I help you with?',
      choices: [
        { label: 'How do I move around?', next: 'moving' },
        { label: 'How do I enter a room?', next: 'rooms' },
        { label: 'Where am I?', next: 'where' },
        { label: 'Goodbye', next: null },
      ],
    },
    moving: {
      speaker: 'Sage Mira',
      text: 'Use the arrow keys or WASD to walk. You can also click or tap anywhere on the floor and you will walk there on your own.',
      choices: [
        { label: 'Anything else?', next: 'start' },
        { label: 'Goodbye', next: null },
      ],
    },
    rooms: {
      speaker: 'Sage Mira',
      text: 'Walk up to a door and a prompt will appear. Press E (or click the prompt) to go through. Every chamber has a door that leads back here.',
      choices: [
        { label: 'Anything else?', next: 'start' },
        { label: 'Goodbye', next: null },
      ],
    },
    where: {
      speaker: 'Sage Mira',
      text: 'This is the Great Hall, the entrance to the castle. You arrived on the glowing pad near the south end. The West and East Chambers lie behind the two doors on the north wall.',
      choices: [
        { label: 'Anything else?', next: 'start' },
        { label: 'Goodbye', next: null },
      ],
    },
  },
}
